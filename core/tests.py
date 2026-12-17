import os
from io import StringIO
from unittest.mock import patch
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from core.forms import ContactForm
from core.models import ContactSubmission

class CoreViewsTest(TestCase):
    def test_home_page_status_code(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'hero-bg')

    def test_about_page_status_code(self):
        response = self.client.get(reverse('about'))
        self.assertEqual(response.status_code, 200)

    def test_contact_page_status_code(self):
        response = self.client.get(reverse('contact'))
        self.assertEqual(response.status_code, 200)

    def test_404_error_page(self):
        response = self.client.get('/non-existent-page-url-404/')
        self.assertEqual(response.status_code, 404)
        self.assertTemplateUsed(response, '404.html')

    def test_blog_section_removed(self):
        home_response = self.client.get(reverse('home'))
        self.assertNotContains(home_response, '/blog/')

        blog_response = self.client.get('/blog/')
        self.assertEqual(blog_response.status_code, 404)

        sitemap_response = self.client.get('/sitemap.xml')
        self.assertEqual(sitemap_response.status_code, 200)
        self.assertNotContains(sitemap_response, '/blog/')

class ContactFormTest(TestCase):
    def test_valid_contact_form(self):
        data = {
            'name': 'Test User',
            'email': 'test@example.com',
            'subject': 'Test Subject',
            'message': 'This is a test message.'
        }
        form = ContactForm(data=data)
        self.assertTrue(form.is_valid())

    def test_invalid_email_contact_form(self):
        data = {
            'name': 'Test User',
            'email': 'invalid-email',
            'subject': 'Test Subject',
            'message': 'This is a test message.'
        }
        form = ContactForm(data=data)
        self.assertFalse(form.is_valid())

    def test_missing_fields_contact_form(self):
        data = {
            'name': '',
            'email': '',
            'subject': '',
            'message': ''
        }
        form = ContactForm(data=data)
        self.assertFalse(form.is_valid())

    def test_contact_form_submission_creates_record(self):
        data = {
            'name': 'Test User',
            'email': 'test@example.com',
            'subject': 'Test Subject',
            'message': 'This is a test message.'
        }
        response = self.client.post(reverse('contact'), data)
        self.assertEqual(ContactSubmission.objects.count(), 1)
        self.assertEqual(response.status_code, 302) # Redirects on success

    def test_contact_form_honeypot_spam_detected(self):
        data = {
            'name': 'Spam Bot',
            'email': 'bot@spam.com',
            'subject': 'Buy Cheap Viagra',
            'message': 'Spam content here.',
            'honeypot': 'I am a bot filling hidden fields'
        }
        form = ContactForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('Bot submission detected.', form.non_field_errors())


class EnsureSuperuserCommandTest(TestCase):
    def test_skips_when_env_vars_missing(self):
        out = StringIO()
        with patch.dict(os.environ, {'DJANGO_SUPERUSER_USERNAME': '', 'DJANGO_SUPERUSER_PASSWORD': ''}):
            call_command('ensure_superuser', stdout=out)
        self.assertIn('Skipping superuser creation', out.getvalue())
        self.assertEqual(get_user_model().objects.filter(is_superuser=True).count(), 0)

    def test_creates_superuser_and_is_idempotent(self):
        User = get_user_model()
        out = StringIO()
        env = {
            'DJANGO_SUPERUSER_USERNAME': 'testadmin',
            'DJANGO_SUPERUSER_EMAIL': 'testadmin@example.com',
            'DJANGO_SUPERUSER_PASSWORD': 'StrongTestPassword123!',
        }
        with patch.dict(os.environ, env):
            call_command('ensure_superuser', stdout=out)
            self.assertTrue(User.objects.filter(username='testadmin', is_superuser=True).exists())

            out_second = StringIO()
            call_command('ensure_superuser', stdout=out_second)
            self.assertIn('already exists', out_second.getvalue())
            self.assertEqual(User.objects.filter(username='testadmin').count(), 1)
