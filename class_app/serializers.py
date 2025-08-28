from rest_framework import serializers
from .models import ClassRoom
from app_1.models import Student

# Serializer for Student to show basic info when linked to a class
class StudentInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'name', 'roll_number']  # Show minimal info

# Serializer for ClassRoom
class ClassRoomSerializer(serializers.ModelSerializer):
    students = StudentInfoSerializer(many=True, read_only=True)  
    # 'students' comes from related_name='students' in Student model

    class Meta:
        model = ClassRoom
        fields = ['id', 'class_name', 'section', 'students']
        # Includes all details of a class along with enrolled students
