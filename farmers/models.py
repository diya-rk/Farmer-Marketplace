
from django.db import models
from django.contrib.auth.models import User


class FarmerDetails(models.Model):

    FARMING_CHOICES = [
        ('organic', 'Organic Farming'),
        ('traditional', 'Traditional Farming'),
        ('modern', 'Modern Farming'),
        ('mixed', 'Mixed Farming'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    farm_name = models.CharField(max_length=150)

    farm_location = models.CharField(max_length=255)

    land_area = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    farming_type = models.CharField(
        max_length=20,
        choices=FARMING_CHOICES
    )

    years_of_experience = models.PositiveIntegerField(default=0)

    about = models.TextField(blank=True)

    def __str__(self):
        return self.farm_name
