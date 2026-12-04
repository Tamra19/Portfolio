import logging
import os
import uuid

import requests
from django.core.files.base import ContentFile

logger = logging.getLogger(__name__)

try:
    import cloudinary
    import cloudinary.uploader
    import cloudinary.utils
    from cloudinary_storage.storage import MediaCloudinaryStorage

    class SmartMediaCloudinaryStorage(MediaCloudinaryStorage):
        """
        Custom Cloudinary storage backend that:
        1. Categorizes files by extension or path (image, video, raw).
        2. Uses explicit public_id paths so uploads behave consistently across
           both Fixed-Folder and Dynamic-Folder Cloudinary accounts.
        3. Falls back to signed API download URLs in _open() when public CDN
           delivery is restricted (e.g. Cloudinary's default PDF restriction).
        """

        def _get_resource_type(self, name):
            ext = os.path.splitext(name)[1].lower()
            normalized = name.replace('\\', '/')
            if (
                ext in ['.mp4', '.mov', '.avi', '.webm', '.mkv']
                or '/videos/' in normalized
                or normalized.startswith('projects/videos/')
            ):
                return 'video'
            elif ext in ['.pdf', '.doc', '.docx', '.zip', '.tar', '.gz']:
                return 'raw'
            return 'image'

        def _upload(self, name, content):
            resource_type = self._get_resource_type(name)
            base, ext = os.path.splitext(name)
            suffix = uuid.uuid4().hex[:8]
            if resource_type == 'raw':
                public_id = f'{base}_{suffix}{ext}'
            else:
                public_id = f'{base}_{suffix}'
            return cloudinary.uploader.upload(
                content,
                public_id=public_id,
                resource_type=resource_type,
                tags=self.TAG,
            )

        def _open(self, name, mode='rb'):
            resource_type = self._get_resource_type(name)
            prefixed_name = self._prepend_prefix(name)

            candidate_urls = [self._get_url(name)]
            if prefixed_name != name:
                candidate_urls.append(
                    cloudinary.CloudinaryResource(
                        name, default_resource_type=resource_type
                    ).url
                )

            candidate_ids = [prefixed_name]
            if prefixed_name != name:
                candidate_ids.append(name)

            for cid in candidate_ids:
                candidate_urls.append(
                    cloudinary.utils.private_download_url(
                        cid, None, resource_type=resource_type, type='upload'
                    )
                )
                if resource_type == 'raw' and cid.lower().endswith('.pdf'):
                    candidate_urls.append(
                        cloudinary.utils.private_download_url(
                            os.path.splitext(cid)[0],
                            'pdf',
                            resource_type='image',
                            type='upload',
                        )
                    )

            last_status = None
            for url in candidate_urls:
                response = requests.get(url, timeout=15)
                if response.status_code == 200:
                    file = ContentFile(response.content)
                    file.name = name
                    file.mode = mode
                    return file
                last_status = response.status_code

            logger.warning(
                "Unable to fetch '%s' from Cloudinary (last HTTP status: %s).",
                name,
                last_status,
            )
            raise FileNotFoundError(
                f"Could not open '{name}' from Cloudinary (HTTP {last_status})."
            )
except ImportError:
    pass
