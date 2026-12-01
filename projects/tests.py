from django.test import TestCase
from django.urls import reverse
from projects.models import Project, ProjectCategory
from datetime import date

class ProjectModelTest(TestCase):
    def setUp(self):
        self.category = ProjectCategory.objects.create(name='Web Development')
        self.project = Project.objects.create(
            title='Test Project',
            short_description='Short description',
            detailed_description='Detailed description here',
            technologies='Python, Django',
            date=date.today(),
            category=self.category
        )

    def test_project_creation(self):
        self.assertEqual(self.project.title, 'Test Project')
        self.assertEqual(self.project.slug, 'test-project') # Auto slug

    def test_category_slug_creation(self):
        self.assertEqual(self.category.slug, 'web-development')

class ProjectViewsTest(TestCase):
    def setUp(self):
        self.project = Project.objects.create(
            title='Test Project',
            short_description='Short description',
            detailed_description='Detailed description',
            date=date.today()
        )

    def test_project_list_status_code(self):
        response = self.client.get(reverse('projects:project_list'))
        self.assertEqual(response.status_code, 200)

    def test_project_detail_status_code(self):
        response = self.client.get(reverse('projects:project_detail', args=[self.project.slug]))
        self.assertEqual(response.status_code, 200)
