from rest_framework import  viewsets
from rest_framework.filters import SearchFilter

from .models import Category, Tag, Post
from .permissions import IsAdminOrReadOnly, IsAuthorOrReadOnly
from .serializers import CategorySerializer, TagSerializer, PostSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]
    search_fields = [
        'name',
    ]


class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [IsAdminOrReadOnly]
    search_fields = [
        'name',
    ]


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.select_related('category','author').prefetch_related('tags').all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthorOrReadOnly]
    search_fields = [
        'title',
        'slug',
        'content',
    ]


    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
