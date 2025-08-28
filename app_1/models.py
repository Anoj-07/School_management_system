from django.db import models
from class_app.models import ClassRoom

# Create your models here.
# for Student model

class Student(models.Model):
    name = models.CharField(max_length = 100)
    roll_number = models.CharField(max_length=20, unique=True)
    dob = models.DateField()
    classroom = models.ForeignKey(ClassRoom, on_delete=models.CASCADE , related_name='students')
    parent_name = models.CharField(max_length=100)
    parent_contact = models.CharField(max_length=15)

    def __str__(self):
        return F"{self.name} ({self.roll_number})"