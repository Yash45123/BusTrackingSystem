from django.db import models

# Create your models here.
from django.db import models
from drivers.models import Driver

class Bus(models.Model):
    bus_number = models.CharField(max_length=20)
    capacity = models.IntegerField()
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE)

    def __str__(self):
        return self.bus_number