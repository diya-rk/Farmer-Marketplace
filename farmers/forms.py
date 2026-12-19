
from django import forms
from .models import FarmerDetails


class FarmerDetailsForm(forms.ModelForm):

    class Meta:
        model = FarmerDetails

        fields = [
            'farm_name',
            'farm_location',
            'land_area',
            'farming_type',
            'years_of_experience',
            'about',
        ]

        widgets = {
            'farm_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your farm name'
            }),

            'farm_location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter farm location'
            }),

            'land_area': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter land area'
            }),

            'farming_type': forms.Select(attrs={
                'class': 'form-select'
            }),

            'years_of_experience': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Years of experience'
            }),

            'about': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Tell us about your farm'
            }),
        }
