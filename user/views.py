import random
from django.core.mail import send_mail
from .serializers import *
from rest_framework import status
from rest_framework.response import Response
from .models import Users,Email_code
from rest_framework.generics import CreateAPIView,GenericAPIView,RetrieveUpdateAPIView
from rest_framework.views import APIView
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authentication import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from django.conf import settings
from datetime import datetime
def send_email(user):
    active_codes=Email_code.objects.filter(user=user,finished_at__gte=datetime.now())
    if active_codes.exists():
        raise ValidationError({'message':'sizda active code bor'})
    code=random.randint(100000,999999)
    code_create=Email_code.objects.create(
        user=user,
        code=code,
    )
    try:
        send_mail(
            'Tasdiqlash kodi',
            f"Sizning ro'yxatdan o'tish kodingiz: {code}",
            settings.EMAIL_HOST_USER,
            [user.email],
            fail_silently=False,
        )
        return True
    except Exception as e:
        raise ValidationError({'message':f" Email yuborishda xatolik: {e}"})

class Register(GenericAPIView):
    serializer_class = RegisterSerializers

    def post(self,request):
        serializers=RegisterSerializers(data=request.data)
        serializers.is_valid(raise_exception=True)
        user=serializers.save()
        send_email(user)
        Refresh_token=RefreshToken.for_user(user)
        response={
            'status':status.HTTP_201_CREATED,
            "message": "Foydalanuvchi muvaffaqiyatli yaratildi. Tasdiqlash kodi yuborildi.",
            'data':serializers.data,
            'refresh_token': str(Refresh_token),
            'access_token': str(Refresh_token.access_token)
        }

        return Response(response)

class VerifyEmailView(APIView):
    permission_classes = (IsAuthenticated, )
    def post(self,request):
        user=request.user
        code=self.request.data.get('code')

        user_code=Email_code.objects.filter(code=code,user=user,finished_at__gte=datetime.now(),is_active=True)
        if not user_code.exists():
            raise ValidationError({'message':'Kodingiz xato yoki eskirgan','status':status.HTTP_400_BAD_REQUEST})

        user_code.update(is_active=False)

        response={
            'status':status.HTTP_200_OK,
            'message':'Kodingiz Tasdiqlandi'
        }
        return Response(response)


class GetVerifyView(APIView):
    permission_classes = (IsAuthenticated, )
    def post(self,request):
        user=request.user
        code=send_email(user)
        if code:
            response={
                'status': status.HTTP_201_CREATED,
                "message": "Foydalanuvchi muvaffaqiyatli yaratildi. Tasdiqlash kodi yuborildi.",
            }
        return Response(response)

class Login(APIView):
    permission_classes = (IsAuthenticated, )
    def post(self,request):
        username=self.request.data.get('username')
        password=self.request.data.get('password')

        user=authenticate(username=username,password=password)
        if not user:
             raise ValidationError({'message':'parol yoki username xato'})


        response={
            'status':status.HTTP_200_OK,
            'message':"Siz muffaqiyatli ro'yxatdan o'tdiz!",

        }

        return Response(response)

class Logout(APIView):
    permission_classes = (IsAuthenticated, )
    def post(self,request):
        try:
            refresh_token = self.request.data.get('refresh_token')
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({'message': 'Logout qilindi'}, status=status.HTTP_200_OK)
        except Exception:
            return Response({'error': 'Token xato'}, status=status.HTTP_400_BAD_REQUEST)

class Profilupdate(RetrieveUpdateAPIView):
    serializer_class = ProfilSerializers
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user

class ChangePassword(APIView):
    permission_classes = (IsAuthenticated, )
    def post(self,request):
        serializer=ChangePasswordSerailizers(data=request.data,instance=request.user,)
        serializer.is_valid(raise_exception=True)
        serializer.save(instance=request.user)

        response={
            'status':status.HTTP_200_OK,
            'message':'parol almashti'
        }
        return Response(response)





