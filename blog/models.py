# blog/models.py
from django.db import models

class User(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)

    def __str__(self):
        return f"{self.first_name}{self.last_name}"

class Post(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(
        #"auth.User",
        User,
        on_delete=models.CASCADE,
    ) # new
    body = models.TextField()
    
    def __str__(self):
        return self.title
