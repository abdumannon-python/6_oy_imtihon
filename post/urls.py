from django.urls import path
from .views import *

urlpatterns = [
    path('posts/', PostListCreate.as_view(), name='post-list-create'),
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('like/',LikePostView.as_view()),
    path('posts-set/',PostUpdatedeleteView.as_view(),name='post-set'),
    path('post-list',PostListView.as_view()),
]
