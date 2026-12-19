from django import forms
from .models import SupportInformation


class SupportInformationForm(forms.ModelForm):

    class Meta:
        model = SupportInformation
        fields = ['title', 'category', 'description']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter information title'
            }),

            'category': forms.Select(attrs={
                'class': 'form-control'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Enter farming information'
            }),
        }