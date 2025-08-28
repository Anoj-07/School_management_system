from django.db import models
from app_1.models import Student
from class_app.models import ClassRoom

# Create your models here.
class Attendance(models.Model):
    STATUS_CHOICES =[
        ('p', 'Present'),
        ('a', 'Absent'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendances')
    classroom = models.ForeignKey(ClassRoom, on_delete=models.CASCADE, related_name='attendances')
    date = models.DateField()
    status = models.CharField(max_length= 1, choices=STATUS_CHOICES)

    class Meta:
        unique_together = ('student', 'date') # Each student has only one record per day

    def __str__(self):
        return f"{self.student.name} - {self.date} - {self.status}"

