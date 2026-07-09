from django import forms
from .models import Route, BusStop

class RouteForm(forms.ModelForm):
    class Meta:
        model = Route
        fields = '__all__'

class BusStopForm(forms.ModelForm):
    class Meta:
        model = BusStop
        fields = '__all__'