
from django.db import models
from django.contrib.auth.models import User


class QueryHistory(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='query_history'
    )

    question = models.TextField()

    generated_sql = models.TextField()

    explanation = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question[:50]

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Query History'
        verbose_name_plural = 'Query Histories'
