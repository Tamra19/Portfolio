from django.contrib import admin
from .models import SocialLink, ContactSubmission

@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ('platform', 'url', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    list_filter = ('platform', 'is_active')
    ordering = ('display_order',)

@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'submitted_at', 'is_read')
    list_filter = ('is_read', 'submitted_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('name', 'email', 'subject', 'message', 'submitted_at')
    list_editable = ('is_read',)
    
    def has_add_permission(self, request):
        return False  # Contact submissions should only be created via the contact form
