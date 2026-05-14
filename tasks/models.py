from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Task(models.Model):
    # This links the task to a specific user (foreign key)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    # The title of the task
    title = models.CharField(max_length=200)

    # Description of the task
    description = models.TextField(blank=True)

    # The choice field for Status to prevent confusion
    STATUS_CHOICES = [
        ('TODO', 'To Do'),
        ('IN_PROGRESS', 'In Progress'),
        ('DONE', 'Done'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='TODO')

    # Automatically add the date when created
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title