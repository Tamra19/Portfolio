import mimetypes
import os
from django.http import HttpResponse, Http404
from django.shortcuts import render
from .models import SkillCategory, Certification, Resume


def resume_page(request):
    categories = SkillCategory.objects.prefetch_related('skills').all()
    certifications = Certification.objects.all()
    active_resume = Resume.objects.filter(is_active=True).first()

    return render(request, 'resume/resume_page.html', {
        'categories': categories,
        'certifications': certifications,
        'resume': active_resume,
    })


def download_resume(request):
    active_resume = Resume.objects.filter(is_active=True).first()
    if active_resume and active_resume.file:
        filename = os.path.basename(active_resume.file.name)
        content_type, _ = mimetypes.guess_type(filename)
        content_type = content_type or 'application/pdf'
        try:
            with active_resume.file.open('rb') as fh:
                response = HttpResponse(fh.read(), content_type=content_type)
                response['Content-Disposition'] = f'inline; filename="{filename}"'
                return response
        except (FileNotFoundError, OSError, ValueError):
            pass
    raise Http404("Resume not found")
