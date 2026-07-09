from django.db import models

# Create your models here.
from django.db import models
from students.models import Student
from buses.models import Bus

class Pass(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE)
    issue_date = models.DateField()
    expiry_date = models.DateField()
    status = models.CharField(max_length=20)

    def __str__(self):
        return self.student.name