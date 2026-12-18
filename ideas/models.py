from django.db import models

class Idea(models.Model):
    class Status(models.TextChoices):
        OPEN = 'open', 'Open'
        PLANNED = 'planned', 'Planned'
        IN_PROGRESS = 'in_progress', 'In Progress'
        DONE = 'done', 'Done'

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.OPEN)
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.title
