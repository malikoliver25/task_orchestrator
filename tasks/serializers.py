from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        # These are the specific "columns" we want to send to the frontend
        fields = ['id', 'title', 'description', 'status', 'created_at']