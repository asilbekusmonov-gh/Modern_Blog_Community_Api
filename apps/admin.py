from django.contrib import admin
from django.contrib.admin import ModelAdmin

from apps.models import Post, Like


class LikeInline(admin.StackedInline):
    model = Like
    extra = 0


@admin.register(Post)
class PostAdmin(ModelAdmin):
    inlines = [LikeInline]
    list_display = 'title', 'content',
    readonly_fields = 'views_count',
