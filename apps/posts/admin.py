from django.contrib import admin

from .models import Post, Category, Tag


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'slug',
        'created_at',
    ]

    search_fields = [
        'name',
        'slug',
    ]

    readonly_fields = [
        'slug',
        'created_at',
    ]

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'slug',
        'created_at',
    ]

    search_fields = [
        'name',
        'slug',
    ]

    readonly_fields = [
        'slug',
        'created_at',
    ]

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'author',
        'category',
        'status',
        'published_at',
        'created_at',
    ]

    list_filter = [
        'status',
        'category',
        'tags',
        'published_at',
        'created_at',
    ]

    search_fields = [
        'title',
        'content',
        'author__email',
        'category__name',
        'tag__name',
    ]

    readonly_fields = [
        'slug',
        'created_at',
        'updated_at',
        'published_at',
    ]

    filter_horizontal = [
        'tags',
    ]

    list_select_related = [
        'author',
        'category',
    ]