from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, Http404
from django.conf import settings
import os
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
        file_path = active_resume.file.path
        if os.path.exists(file_path):
            with open(file_path, 'rb') as fh:
                response = HttpResponse(fh.read(), content_type="application/pdf")
                response['Content-Disposition'] = 'inline; filename=' + os.path.basename(file_path)
                return response
    raise Http404("Resume not found")
