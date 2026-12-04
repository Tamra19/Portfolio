import os

try:
    from cloudinary_storage.storage import MediaCloudinaryStorage

    class SmartMediaCloudinaryStorage(MediaCloudinaryStorage):
        """
        Custom Cloudinary storage backend that automatically categorizes
        files by extension or upload path (images, videos, or raw documents)
        so that media types are handled properly by Cloudinary's API.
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
except ImportError:
    pass
