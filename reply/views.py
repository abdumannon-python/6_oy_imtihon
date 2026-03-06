from django.shortcuts import render,get_object_or_404
from .serializers import WishlistSerializers
from .models import Wishlist
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.exceptions import ValidationError
from rest_framework.generics import ListAPIView
from rest_framework import status
from post.views import StandardResultsSetPagination

class WishlistView(APIView):
    permission_classes = (IsAuthenticated, )
    def post(self,request):
        user=request.user
        post_id=self.request.data.get("post")
        serializer=WishlistSerializers(data=request.data)
        serializer.is_valid()
        if not serializer.is_valid():
            raise ValidationError({'message':'post topilmadi'})

        wishlist, get=Wishlist.objects.get_or_create(user=user,post_id=post_id)
        if not get:
            wishlist.delete()
            return Response({
                "message": "Wishlist olib tashlandi",
            }, status=status.HTTP_200_OK)
        return Response({
            "message": "wishlist bosildi",
        }, status=status.HTTP_201_CREATED)

class WishlistListView(ListAPIView):
    permission_classes = (IsAuthenticated, )
    serializer_class = WishlistSerializers
    pagination_class = StandardResultsSetPagination
    def get_queryset(self):
        user=self.request.user
        return Wishlist.objects.filter(user=user).order_by('created_at')