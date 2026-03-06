from .models import *
from rest_framework import serializers

from rest_framework import serializers
from .models import Post

class PostSerializers(serializers.ModelSerializer):
    class PostSerializer(serializers.ModelSerializer):
        category = serializers.PrimaryKeyRelatedField(
            queryset=Category.objects.all()
        )

    likes_count = serializers.SerializerMethodField()
    class Meta:
        model = Post
        fields = (
            'id',
            'title','category','likes_count',
            'content', 'image', 'views_count',
            'allow_comments', 'created', 'updated'
        )
    def get_likes_count(self,like):
        return like.likes.count()

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id','name')


class LikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = LikePost
        fields = ('post',)

