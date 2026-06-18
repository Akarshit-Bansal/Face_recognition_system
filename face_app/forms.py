from django import forms
from .models import FaceData

class FaceDataForm(forms.ModelForm):
    class Meta:
        model = FaceData
        fields = ['name', 'image']
