from django.shortcuts import render, get_object_or_404
from .models import Project, ProjectCategory

def project_list(request):
    categories = ProjectCategory.objects.all()
    
    category_slug = request.GET.get('category')
    if category_slug:
        projects = Project.objects.filter(category__slug=category_slug)
    else:
        projects = Project.objects.all()
        
    return render(request, 'projects/project_list.html', {
        'projects': projects,
        'categories': categories,
        'current_category': category_slug
    })

def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    return render(request, 'projects/project_detail.html', {'project': project})
