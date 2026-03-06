from django.db import models
from post.models import *
from user.models import *

class Comment(models.Model):
    user=models.ForeignKey(Users,on_delete=models.CASCADE,related_name='comments')
    post=models.ForeignKey(Post,on_delete=models.CASCADE,related_name='posts')
    created_at=models.DateTimeField(auto_now_add=True)
    text=models.TextField()

class Wishlist(models.Model):
    user = models.ForeignKey(Users, on_delete=models.CASCADE, related_name='wishlist')
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='wishlist_post')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together=('user','post')

    def __str__(self):
        return f"{self.user.username}---> {self.post}"