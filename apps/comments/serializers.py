from rest_framework import serializers

from .models import Comment

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = (
            'id',
            'post',
            'author',
            'body',
            'created_at',
            'updated_at',
        ),
        read_only_fields = (
            'id',
            'author',
            'created_at',
            'updated_at',
        )

