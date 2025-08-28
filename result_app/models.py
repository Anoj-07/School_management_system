from django.db import models
from app_1.models import Student
from class_app.models import ClassRoom

# Create your models here.
class Result(models.Model):
    name = models.CharField(max_length=100)
    classroom = models.ForeignKey(ClassRoom, on_delete=models.CASCADE, related_name="result")

    def __str__(self):
        return f"{self.name} ({self.classroom.name})"


class Exam(models.Model):
    EXAM_TYPE_CHOICES = [
        ('midterm', 'Midterm'),
        ('final', 'Final'),
        ('quiz', 'Quiz'),
    ]

    name = models.CharField(max_length=50)  # Name of the exam (like "Math Midterm 2025")
    classroom = models.ForeignKey(ClassRoom, on_delete=models.CASCADE, related_name='exams')
    exam_types = models.CharField(max_length=20, choices=EXAM_TYPE_CHOICES)
    date = models.DateField()

    def __str__(self):
        return f'{self.name} - {self.classroom.name}'