from django.db import models

# Create your models here.
from django.db import models

class Driver(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=10)
    license_no = models.CharField(max_length=50)

    def __str__(self):
        return self.name