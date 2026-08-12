from django.db import models
from django.conf import settings
from apps.posts.models import Post


class Comment(models.Model):
    post = models.ForeignKey(
        Post,
        related_name='comments',
        on_delete=models.CASCADE,
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='comments',
    )
    body = models.TextField()
    created_at = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
    )
    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['post', '-created_at']),
        ]
        verbose_name = 'Comment'
        verbose_name_plural = 'Comments'

    def __str__(self):
        author_username = self.author.email if self.author else "Deleted User"
        truncated_body = self.body[:15] + "..." if len(self.body) > 15 else self.body
        return f"Comment by {author_username} on '{self.post.title[:20]}...': {truncated_body}"
