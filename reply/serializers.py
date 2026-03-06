from rest_framework import serializers
from .models import Wishlist


class WishlistSerializers(serializers.ModelSerializer):
    class Meta:
        model:Wishlist
        fields=("post", )

