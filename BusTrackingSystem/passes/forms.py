from django import forms
from .models import Pass

class PassForm(forms.ModelForm):
    class Meta:
        model = Pass
        fields = '__all__'