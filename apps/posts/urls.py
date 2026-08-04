from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import CategoryViewSet, TagViewSet, PostViewSet

router = DefaultRouter()
router.register('categories', CategoryViewSet, basename='category')
router.register('tags', TagViewSet, basename='tag')
router.register('posts', PostViewSet, basename='post')

app_name = 'posts'

urlpatterns = [
    path('', include(router.urls)),
]
