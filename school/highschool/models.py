from django.db import models

# Create your models here.


class Post(models.Model):
    title = models.CharField(max_length=200)
    writer = models.CharField(max_length=100)
    content = models.TextField()
    image = models.ImageField(upload_to="uploads/", blank=True, null=True)

    def __str__(self):
        return self.title
