from django.db import models

# Create your models here.
from django.db import models
from students.models import Student

class Complaint(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    complaint = models.TextField()
    status = models.CharField(max_length=20, default="Pending")

    def __str__(self):
        return self.student.name