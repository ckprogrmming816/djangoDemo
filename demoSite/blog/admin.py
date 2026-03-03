from django.contrib import admin
from .models import Post, Type

# Register your models here.

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id','title', 'type', 'is_published', 'publish_time']
    list_filter = ['is_featured_post','publish_time']
    search_fields = ['body']
    ordering = ['publish_time']

admin.site.register(Type)