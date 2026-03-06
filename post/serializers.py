from .models import *
from rest_framework import serializers

from rest_framework import serializers
from .models import Post

class PostSerializers(serializers.ModelSerializer):
    class PostSerializer(serializers.ModelSerializer):
        category = serializers.PrimaryKeyRelatedField(
            queryset=Category.objects.all()
        )

    views_count=serializers.SerializerMethodField()
    likes_count = serializers.SerializerMethodField()
    class Meta:
        model = Post
        fields = (
            'id',
            'title','category','likes_count',
            'content', 'image', 'views_count',
            'allow_comments', 'created', 'updated','is_active'
        )
        read_only_fields = (
            'id',
            'likes_count',
            'views_count',
            'created',
            'updated'
            'is_active'
        )

    def get_likes_count(self,like):
        return like.likes.count()

    def get_views_count(self,views):
        return views.view.count()

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id','name')


class LikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = LikePost
        fields = ('post',)


class PostListSerializers(serializers.ModelSerializer):
    views_count = serializers.SerializerMethodField()
    likes_count = serializers.SerializerMethodField()
    class Meta:
        model = Post
        fields = (
            'title', 'category', 'likes_count',
            'content', 'image', 'views_count',
            'created',
        )

    def get_likes_count(self,like):
        return like.likes.count()

    def get_views_count(self,views):
        return views.view.count()


class PostDetailSerializers(serializers.ModelSerializer):
    views_count = serializers.SerializerMethodField()
    likes_count = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = (
            'title', 'category', 'likes_count',
            'content', 'image', 'views_count',
            'created',
        )

    def get_likes_count(self, like):
        return like.likes.count()

    def get_views_count(self, views):
        return views.view.count()

