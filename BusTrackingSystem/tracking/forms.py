from django import forms
from .models import GPSLocation

class GPSLocationForm(forms.ModelForm):
    class Meta:
        model = GPSLocation
        fields = '__all__'