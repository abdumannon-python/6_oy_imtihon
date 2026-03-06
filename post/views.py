from django.shortcuts import render,get_object_or_404
from .serializers import *
from .models import *
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from rest_framework.generics import CreateAPIView,ListCreateAPIView,ListAPIView,RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticatedOrReadOnly,IsAuthenticated,AllowAny
from rest_framework.views import APIView
from rest_framework import status


from rest_framework.pagination import PageNumberPagination

class StandardResultsSetPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100




class PostListCreate(ListCreateAPIView):
    serializer_class = PostSerializers
    permission_classes = (IsAuthenticated, )
    pagination_class = StandardResultsSetPagination
    def get_queryset(self):
        user=self.request.user
        return Post.objects.filter(user=user).order_by('-created')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class PostUpdatedeleteView(RetrieveUpdateDestroyAPIView):
    permission_classes = (IsAuthenticated, )
    serializer_class = PostSerializers
    pagination_class = StandardResultsSetPagination
    def get_queryset(self):
        user=self.request.user
        return Post.objects.filter(user=user).order_by('-created')


class CategoryListView(ListAPIView):
    queryset = Category.objects.all().order_by('-created_at')
    serializer_class = CategorySerializer
    permission_classes = (AllowAny, )



class LikePostView(APIView):
    permission_classes = (IsAuthenticated, )
    def post(self,request):
        user=request.user
        post_id=self.request.data.get("post")
        serializer=LikeSerializer(data=request.data)
        serializer.is_valid()
        if not serializer.is_valid():
            raise ValidationError({'message':'post topilmadi'})
        like, created = LikePost.objects.get_or_create(user=user, post_id=post_id)

        if not created:
            like.delete()
            return Response({
                "message": "Like olib tashlandi",
            }, status=status.HTTP_200_OK)
        return Response({
            "message": "Like bosildi",
        }, status=status.HTTP_201_CREATED)

class PostListView(ListAPIView):
    permission_classes = (AllowAny, )
    queryset = Post.objects.all()
    serializer_class = PostListSerializers
    pagination_class = StandardResultsSetPagination

