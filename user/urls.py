from django.urls import path
from .views import *

urlpatterns = [
    path('register/', Register.as_view(), name='auth-register'),
    path('verify-code/',VerifyEmailView.as_view(),name='verify-code'),
    path('get-new-code/',GetVerifyView.as_view()),
    path('login/',Login.as_view(),name='login'),
    path("logout/",Logout.as_view()),
]