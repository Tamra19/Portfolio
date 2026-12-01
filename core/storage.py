import os

try:
    from cloudinary_storage.storage import MediaCloudinaryStorage

    class SmartMediaCloudinaryStorage(MediaCloudinaryStorage):
        """
        Custom Cloudinary storage backend that automatically categorizes
        files by extension (images, videos, or raw documents like PDFs)
        so that media types are handled properly by Cloudinary's API.
        """
        def _get_resource_type(self, name):
            ext = os.path.splitext(name)[1].lower()
            if ext in ['.mp4', '.mov', '.avi', '.webm', '.mkv']:
                return 'video'
            elif ext in ['.pdf', '.doc', '.docx', '.zip', '.tar', '.gz']:
                return 'raw'
            return 'image'
except ImportError:
    pass
