from rest_framework import serializers

from .models import Category, Tag, Post


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = (
            'id',
            'name',
            'slug',
        )
        read_only_fields = (
            'id',
            'slug'
        )


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = (
            'id',
            'name',
            'slug'
        )
        read_only_fields = (
            'id',
            'slug'
        )


class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = (
            'id',
            'title',
            'slug',
            'content',
            'status',
            'author',
            'category',
            'tags',
            'published_at',
            'created_at',
            'updated_at',
        )
        read_only_fields = (
            'id',
            'slug',
            'author',
            'published_at',
            'created_at',
            'updated_at',
        )
