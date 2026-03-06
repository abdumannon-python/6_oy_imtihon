from django.db import models
from django.contrib.auth.models import AbstractUser
from datetime import datetime,timedelta
from django.utils import timezone
class Users(AbstractUser):
    phone=models.CharField(max_length=13)
    bio=models.TextField()
    email=models.EmailField(unique=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username

class Email_code(models.Model):
    user=models.ForeignKey(Users,on_delete=models.CASCADE,related_name='code')
    code=models.IntegerField()
    created_at=models.DateTimeField(auto_now_add=True)
    finished_at=models.DateTimeField(null=True,blank=True)
    is_active=models.BooleanField(default=True)

    def save(self,*args,**kwargs):
        self.finished_at=timezone.now()+ timedelta(minutes=2)

        Email_code.objects.filter(user=self.user).delete()
        
        super().save(*args,**kwargs)

    def __str__(self):
        return f"{self.user.username} code {self.code}"
