from django.contrib import admin
from .models import Experience, Education

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('position', 'company', 'employment_type', 'start_date', 'end_date', 'currently_working', 'display_order')
    list_filter = ('employment_type', 'currently_working')
    list_editable = ('currently_working', 'display_order')
    search_fields = ('company', 'position', 'technologies')
    ordering = ('-start_date',)

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('degree', 'field_of_study', 'institution', 'start_year', 'end_year', 'display_order')
    list_editable = ('display_order',)
    search_fields = ('institution', 'degree', 'field_of_study')
    ordering = ('-end_year', '-start_year')
