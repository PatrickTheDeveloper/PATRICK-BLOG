from django.db import models

# Create your models here.Below is a title and content syntax for blog post on the admin page
class Post(models.Model):
    title = models.CharField(max_length=200) 
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
