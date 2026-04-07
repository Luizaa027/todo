from django.shortcuts import render
from .models import User 
from .serializers import UserSerialixer
from rest_framework import generics, permissions 

class UserCreateView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerialixer
