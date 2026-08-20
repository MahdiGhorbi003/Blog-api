from rest_framework import viewsets

from .models import Comment
from .serializers import CommentSerializer
from .permissions import IsCommentOwnerOrReadOnly

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsCommentOwnerOrReadOnly]
    search_fields = [
        'body',
    ]
    filterset_fields = [
        'author',
        'post',
    ]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
