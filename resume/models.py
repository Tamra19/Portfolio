from django.db import models
from django.core.exceptions import ValidationError

class SkillCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    display_order = models.IntegerField(default=0)

    class Meta:
        ordering = ['display_order', 'name']
        verbose_name_plural = "Skill Categories"

    def __str__(self):
        return self.name

class Skill(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name='skills')
    display_order = models.IntegerField(default=0)

    class Meta:
        ordering = ['category__display_order', 'display_order', 'name']

    def __str__(self):
        return f"{self.name} ({self.category.name})"

class Certification(models.Model):
    name = models.CharField(max_length=200)
    issuing_organization = models.CharField(max_length=200)
    issue_date = models.DateField()
    credential_url = models.URLField(blank=True, null=True)
    certificate_image = models.FileField(upload_to='certifications/', blank=True, null=True, help_text="Upload image or PDF")
    description = models.TextField(blank=True)
    display_order = models.IntegerField(default=0)

    class Meta:
        ordering = ['display_order', '-issue_date']

    def __str__(self):
        return f"{self.name} - {self.issuing_organization}"

class Resume(models.Model):
    file = models.FileField(upload_to='resumes/')
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True, help_text="Only one resume can be active at a time.")

    class Meta:
        ordering = ['-updated_at']

    def __str__(self):
        status = "Active" if self.is_active else "Inactive"
        return f"Resume updated on {self.updated_at.strftime('%Y-%m-%d')} ({status})"

    def save(self, *args, **kwargs):
        if self.is_active:
            # Set all other resumes to inactive
            Resume.objects.exclude(pk=self.pk).update(is_active=False)
        super().save(*args, **kwargs)
