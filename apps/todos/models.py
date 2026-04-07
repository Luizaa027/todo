from django.db import models
from django.conf import settings

Users = settings.AUTH_USER_MODEL

class Todo(models.Model):
    user = models.ForeignKey(Users, on_delete = models.CASCADE, related_name='todos')
    title = models.CharField(max_length=255, unique=True)
    description = models.TextField()
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to = 'todos/',null=True, blank=True)

    def __str__(self):
        return self.title