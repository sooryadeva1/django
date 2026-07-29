from django.db import models


class CommandLog(models.Model):
    """History of commands issued through the terminal."""

    command = models.CharField(max_length=500)
    agent = models.CharField(max_length=50)
    output = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.command
