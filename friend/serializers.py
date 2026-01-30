
from rest_framework import serializers
from friend.models import Friends



class android_serializer(serializers.ModelSerializer):
    class Meta:
        model=Friends
        fields='__all__'
