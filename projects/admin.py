from django.contrib import admin
from .models import ProjectCategory, Project, ProjectImage

class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1

@admin.register(ProjectCategory)
class ProjectCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'date', 'is_featured', 'display_order')
    list_editable = ('is_featured', 'display_order')
    list_filter = ('is_featured', 'category', 'date')
    search_fields = ('title', 'short_description', 'technologies')
    prepopulated_fields = {'slug': ('title',)}
    ordering = ('display_order', '-date')
    inlines = [ProjectImageInline]
    
    fieldsets = (
        ('General Information', {
            'fields': ('title', 'slug', 'category', 'date')
        }),
        ('Descriptions', {
            'fields': ('short_description', 'detailed_description')
        }),
        ('Media & URLs', {
            'fields': ('thumbnail', 'video_walkthrough', 'github_url', 'live_demo_url')
        }),
        ('Technical & Display', {
            'fields': ('technologies', 'is_featured', 'display_order')
        }),
    )
