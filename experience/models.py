from django.db import models

class Experience(models.Model):
    EMPLOYMENT_TYPES = (
        ('full-time', 'Full-time'),
        ('part-time', 'Part-time'),
        ('contract', 'Contract'),
        ('freelance', 'Freelance'),
        ('internship', 'Internship'),
    )

    company = models.CharField(max_length=200)
    position = models.CharField(max_length=200)
    employment_type = models.CharField(max_length=50, choices=EMPLOYMENT_TYPES, default='full-time')
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True, help_text="Leave blank if currently working here")
    currently_working = models.BooleanField(default=False)
    description = models.TextField(help_text="Describe your responsibilities and achievements")
    technologies = models.CharField(max_length=255, blank=True, help_text="Comma separated technologies used")
    display_order = models.IntegerField(default=0)

    class Meta:
        ordering = ['-start_date', 'display_order']
        verbose_name_plural = "Experience"

    def __str__(self):
        return f"{self.position} at {self.company}"

    def get_technologies_list(self):
        if not self.technologies:
            return []
        return [tech.strip() for tech in self.technologies.split(',') if tech.strip()]


class Education(models.Model):
    institution = models.CharField(max_length=200)
    degree = models.CharField(max_length=200)
    field_of_study = models.CharField(max_length=200)
    start_year = models.IntegerField()
    end_year = models.IntegerField(blank=True, null=True, help_text="Expected or actual graduation year")
    description = models.TextField(blank=True)
    display_order = models.IntegerField(default=0)

    class Meta:
        ordering = ['-end_year', '-start_year']
        verbose_name_plural = "Education"

    def __str__(self):
        return f"{self.degree} in {self.field_of_study} at {self.institution}"
