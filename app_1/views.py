from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet, GenericViewSet
from .models import Student
from .serializers import StudentSerializer

# Create your views here.

class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all() # Fetch all students from the database
    serializer_class = StudentSerializer # Link the serializer to handle input/output data

