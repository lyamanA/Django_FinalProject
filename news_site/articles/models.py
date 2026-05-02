from django.db import models
from django.contrib.auth.models import User
from cloudinary.models import CloudinaryField

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Article(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    image = CloudinaryField('image')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    content = models.TextField()

    likes = models.IntegerField(default=0)
    dislikes = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def short_content(self):
        return self.content[:150]


class Vote(models.Model):
    LIKE = 'like'
    DISLIKE = 'dislike'
    CHOICES = [(LIKE, 'Like'), (DISLIKE, 'Dislike')]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    article = models.ForeignKey(Article, on_delete=models.CASCADE)
    vote = models.CharField(max_length=10, choices=CHOICES)

    class Meta:
        unique_together = ('user', 'article')  # один голос на статью