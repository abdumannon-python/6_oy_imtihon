from django.db import models
from user.models import Users



class Category(models.Model):
    name=models.CharField(max_length=100)
    image=models.ImageField(upload_to='category_image/',null=True,blank=True)
    desc=models.TextField(null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name

class Post(models.Model):
    title=models.CharField(max_length=200)
    user=models.ForeignKey(Users,
                           on_delete=models.CASCADE,
                           related_name='auth_posts')
    content=models.TextField()
    image=models.ImageField(upload_to='post_images',null=True,blank=True)
    category=models.ForeignKey(Category,
                               on_delete=models.SET_NULL,
                               null=True,blank=True,
                               related_name='posts')
    created = models.DateTimeField(auto_now_add=True)
    updated=models.DateTimeField(auto_now=True)
    allow_comments = models.BooleanField(default=True, verbose_name="Izohga ruxsat")
    is_active=models.BooleanField(default=False)

    class Meta:
        ordering=['-created']

    def __str__(self):
        return self.title



class LikePost(models.Model):
    post=models.ForeignKey(Post,on_delete=models.CASCADE,related_name='likes')
    user=models.ForeignKey(Users,on_delete=models.CASCADE, related_name='my_likes')
    created_at=models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('post', 'user')

    def __str__(self):
        return f"{self.user.username} liked {self.post.title}"


class ViewsPost(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='view')
    user = models.ForeignKey(Users, on_delete=models.CASCADE, related_name='my_view')
    created_at = models.DateTimeField(auto_now_add=True)
