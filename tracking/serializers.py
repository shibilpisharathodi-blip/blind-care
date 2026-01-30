from rest_framework import serializers
from blind_person.models import Blind

class android_serialiser(serializers.ModelSerializer):
    class Meta:
        model=Blind
        fields='__all__'