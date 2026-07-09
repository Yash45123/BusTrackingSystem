from django.db import models

# Create your models here.
from django.db import models

class Route(models.Model):
    route_name = models.CharField(max_length=100)
    start_point = models.CharField(max_length=100)
    end_point = models.CharField(max_length=100)

    def __str__(self):
        return self.route_name
class BusStop(models.Model):
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    stop_name = models.CharField(max_length=100)

    def __str__(self):
        return self.stop_name