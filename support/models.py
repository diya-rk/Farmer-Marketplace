from django.db import models


class SupportInformation(models.Model):

    CATEGORY_CHOICES = [
        ('farming_tips', 'Farming Tips'),
        ('crop_cultivation', 'Crop Cultivation'),
        ('fertilizer', 'Fertilizer Management'),
        ('pest_management', 'Pest Management'),
        ('seasonal', 'Seasonal Farming'),
    ]

    title = models.CharField(max_length=200)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title