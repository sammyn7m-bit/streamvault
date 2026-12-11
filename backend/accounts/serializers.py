from django.contrib.auth.models import User
from rest_framework import serializers


# user serializer
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields =[
            "id",
            "username",
            "email",
        ]
 
