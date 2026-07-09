from django.contrib import admin

# Register your models here.
from .models import Route, BusStop

admin.site.register(Route)
admin.site.register(BusStop)