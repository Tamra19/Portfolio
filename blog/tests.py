from django.test import TestCase
from django.urls import reverse
from blog.models import BlogPost

class BlogModelTest(TestCase):
    def setUp(self):
        self.post = BlogPost.objects.create(
            title='Test Blog Post',
            excerpt='Test excerpt',
            content='Test content',
            status='published'
        )

    def test_blog_post_creation(self):
        self.assertEqual(self.post.title, 'Test Blog Post')
        self.assertEqual(self.post.slug, 'test-blog-post')

class BlogViewsTest(TestCase):
    def setUp(self):
        self.post = BlogPost.objects.create(
            title='Test Blog Post',
            excerpt='Test excerpt',
            content='Test content',
            status='published'
        )
        self.draft_post = BlogPost.objects.create(
            title='Draft Post',
            excerpt='Test excerpt',
            content='Test content',
            status='draft'
        )

    def test_blog_list_status_code(self):
        response = self.client.get(reverse('blog:blog_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Blog Post')
        self.assertNotContains(response, 'Draft Post')

    def test_blog_detail_status_code(self):
        response = self.client.get(reverse('blog:blog_detail', args=[self.post.slug]))
        self.assertEqual(response.status_code, 200)

    def test_draft_blog_detail_returns_404(self):
        response = self.client.get(reverse('blog:blog_detail', args=[self.draft_post.slug]))
        self.assertEqual(response.status_code, 404)
