import tempfile
import unittest
from unittest.mock import MagicMock, patch
from django.conf import settings
from django.core.files.base import ContentFile
from django.core.files.storage import Storage
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from resume.models import Resume


class DummyRemoteStorage(Storage):
    """Minimal remote storage backend without local filesystem .path() support."""
    _files = {}

    def _save(self, name, content):
        self._files[name] = content.read()
        return name

    def _open(self, name, mode='rb'):
        if name not in self._files:
            raise FileNotFoundError(name)
        return ContentFile(self._files[name], name=name)

    def exists(self, name):
        return name in self._files

    def delete(self, name):
        self._files.pop(name, None)

    def url(self, name):
        return f'https://cdn.example.com/{name}'


LOCAL_STORAGES = {
    'default': {'BACKEND': 'django.core.files.storage.FileSystemStorage'},
    'staticfiles': {'BACKEND': 'whitenoise.storage.CompressedStaticFilesStorage'},
}


class ResumeViewsTest(TestCase):
    def test_resume_page_status_code(self):
        response = self.client.get(reverse('resume:resume_page'))
        self.assertEqual(response.status_code, 200)

    def test_download_resume_returns_404_when_none_exists(self):
        response = self.client.get(reverse('resume:download_resume'))
        self.assertEqual(response.status_code, 404)

    @override_settings(STORAGES=LOCAL_STORAGES)
    def test_download_resume_streams_local_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            with override_settings(MEDIA_ROOT=tmpdir):
                pdf = SimpleUploadedFile('my_resume.pdf', b'%PDF-1.4 test content', content_type='application/pdf')
                Resume.objects.create(file=pdf, is_active=True)
                response = self.client.get(reverse('resume:download_resume'))
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response['Content-Type'], 'application/pdf')
                self.assertIn('inline;', response['Content-Disposition'])
                self.assertEqual(response.content, b'%PDF-1.4 test content')

    @override_settings(
        STORAGES={
            'default': {'BACKEND': 'resume.tests.DummyRemoteStorage'},
            'staticfiles': {'BACKEND': 'whitenoise.storage.CompressedStaticFilesStorage'},
        }
    )
    def test_download_resume_works_with_remote_storage_without_local_path(self):
        DummyRemoteStorage._files.clear()
        pdf = SimpleUploadedFile('cloud_resume.pdf', b'%PDF-1.4 cloud content', content_type='application/pdf')
        Resume.objects.create(file=pdf, is_active=True)
        response = self.client.get(reverse('resume:download_resume'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'application/pdf')
        self.assertEqual(response.content, b'%PDF-1.4 cloud content')

    @override_settings(STORAGES=LOCAL_STORAGES)
    def test_download_resume_missing_file_returns_404(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            with override_settings(MEDIA_ROOT=tmpdir):
                pdf = SimpleUploadedFile('gone_resume.pdf', b'%PDF-1.4 content', content_type='application/pdf')
                resume = Resume.objects.create(file=pdf, is_active=True)
                resume.file.storage.delete(resume.file.name)
                response = self.client.get(reverse('resume:download_resume'))
                self.assertEqual(response.status_code, 404)


@unittest.skipUnless(settings.USE_CLOUDINARY, "Cloudinary credentials not configured")
class SmartMediaCloudinaryStorageTest(TestCase):
    def test_open_falls_back_to_private_download_on_401(self):
        import cloudinary
        from core.storage import SmartMediaCloudinaryStorage

        cloudinary.config(cloud_name='demo', api_key='123', api_secret='abc', secure=True)
        storage = SmartMediaCloudinaryStorage()

        resp_401 = MagicMock(status_code=401)
        resp_200 = MagicMock(status_code=200, content=b'%PDF-1.4 signed fallback')

        with patch('core.storage.requests.get', side_effect=[resp_401, resp_200]) as mock_get:
            opened = storage._open('media/resumes/cv_123.pdf')
            self.assertEqual(opened.read(), b'%PDF-1.4 signed fallback')
            self.assertEqual(mock_get.call_count, 2)
            self.assertIn('api.cloudinary.com', mock_get.call_args_list[1].args[0])

    def test_upload_sets_explicit_public_id_with_path(self):
        from core.storage import SmartMediaCloudinaryStorage

        storage = SmartMediaCloudinaryStorage()
        with patch('core.storage.cloudinary.uploader.upload', return_value={'public_id': 'media/resumes/cv_abcd1234.pdf'}) as mock_upload:
            content = SimpleUploadedFile('cv.pdf', b'%PDF-1.4')
            storage._upload('media/resumes/cv.pdf', content)
            kwargs = mock_upload.call_args.kwargs
            self.assertEqual(kwargs['resource_type'], 'raw')
            self.assertTrue(kwargs['public_id'].startswith('media/resumes/cv_'))
            self.assertTrue(kwargs['public_id'].endswith('.pdf'))
            self.assertNotIn('folder', kwargs)
