from django.shortcuts import render
from .models import Experience, Education

def experience_list(request):
    experiences = Experience.objects.all()
    educations = Education.objects.all()
    
    return render(request, 'experience/experience_list.html', {
        'experiences': experiences,
        'educations': educations,
    })
