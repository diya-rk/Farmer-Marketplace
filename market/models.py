from django.db import models


class MarketPrice(models.Model):

    CATEGORY_CHOICES = [
        ('vegetables', 'Vegetables'),
        ('fruits', 'Fruits'),
        ('grains', 'Grains'),
        ('pulses', 'Pulses'),
        ('other', 'Other'),
    ]

    crop_name = models.CharField(max_length=150)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    price_per_kg = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    market_name = models.CharField(max_length=200)

    location = models.CharField(max_length=200)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.crop_name