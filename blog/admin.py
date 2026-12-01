from django.contrib import admin
from .models import BlogPost

@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'publication_date', 'created_at')
    list_editable = ('status',)
    list_filter = ('status', 'publication_date')
    search_fields = ('title', 'content', 'tags')
    prepopulated_fields = {'slug': ('title',)}
    ordering = ('-publication_date', '-created_at')
