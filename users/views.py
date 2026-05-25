from rest_framework import generics
from django.contrib.auth.models import User
from users.serializers import UserSerializer
from rest_framework.permissions import AllowAny


class RegistrationView(generics.CreateAPIView):
    serializer_class = UserSerializer
    permission_classes = [AllowAny]




