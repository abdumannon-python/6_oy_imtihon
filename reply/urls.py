from django.urls import path

from .views import *


urlpatterns=[
    path('wishlist/',WishlistView.as_view()),
    path('wishlist-view',WishlistListView.as_view()),
]