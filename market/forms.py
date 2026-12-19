from django import forms
from .models import MarketPrice


class MarketPriceForm(forms.ModelForm):

    class Meta:
        model = MarketPrice

        fields = [
            'crop_name',
            'category',
            'price_per_kg',
            'market_name',
            'location',
        ]

        widgets = {
            'crop_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter crop name'
            }),

            'category': forms.Select(attrs={
                'class': 'form-select'
            }),

            'price_per_kg': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter price per kg'
            }),

            'market_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter market name'
            }),

            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter market location'
            }),
        }