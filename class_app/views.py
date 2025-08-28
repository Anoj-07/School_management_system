from django.shortcuts import render
from .models import ClassRoom
from .serializers import ClassRoomSerializer
from rest_framework.viewsets import ModelViewSet 

# Create your views here.

class ClassRoomViewSet(ModelViewSet):
    queryset = ClassRoom.objects.all()
    serializer_class = ClassRoomSerializer
