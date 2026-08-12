from django.contrib import admin

from .models import Comment


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = [
        'id',
        'post',
        'author',
        'short_content',
        'created_at',
        'updated_at',
    ]

    list_filter = [
        'created_at',
        'updated_at',
    ]

    search_fields = [
        'body',
        'author__email',
        'post__title',

    ]

    ordering = ['-created_at',]
    list_select_related = [
        'author',
        'post',
    ]

    @admin.display(description='Body')
    def short_content(self, obj):
        return obj.body[:30] + '...' if len(obj.body) > 30 else obj.body
