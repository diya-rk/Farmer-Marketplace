from django.contrib import admin
from .models import MarketPrice


@admin.register(MarketPrice)
class MarketPriceAdmin(admin.ModelAdmin):

    list_display = (
        'crop_name',
        'category',
        'price_per_kg',
        'market_name',
        'location',
        'updated_at',
    )

    list_filter = ('category', 'location')

    search_fields = (
        'crop_name',
        'market_name',
        'location',
    )