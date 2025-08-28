from django.db import models
from teacher_app.models import Teacher

# Create your models here.
class ClassRoom(models.Model):
    class_name = models.CharField(max_length=50, help_text="e.g., Grade 1, Grade 2")
    section = models.CharField(max_length=5, help_text="e.g., A, B, C, 1, 2, 3", unique=True)
    class_teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, related_name='classes')

    def __str__(self):
        return f"{self.class_name} - {self.section}"
