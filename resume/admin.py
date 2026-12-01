from django.contrib import admin
from .models import SkillCategory, Skill, Certification, Resume

@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'display_order')
    list_editable = ('display_order',)
    ordering = ('display_order', 'name')

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'display_order')
    list_editable = ('display_order',)
    list_filter = ('category',)
    search_fields = ('name',)
    ordering = ('category', 'display_order', 'name')

@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ('name', 'issuing_organization', 'issue_date', 'display_order')
    list_editable = ('display_order',)
    list_filter = ('issuing_organization', 'issue_date')
    search_fields = ('name', 'issuing_organization')
    ordering = ('display_order', '-issue_date')

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'updated_at', 'is_active')
    list_editable = ('is_active',)
    list_filter = ('is_active',)
