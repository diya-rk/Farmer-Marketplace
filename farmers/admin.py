from django.contrib import admin
from .models import FarmerDetails


@admin.register(FarmerDetails)
class FarmerDetailsAdmin(admin.ModelAdmin):

    list_display = (
        'farm_name',
        'user',
        'farm_location',
        'land_area',
        'farming_type',
        'years_of_experience',
    )

    list_filter = ('farming_type',)

    search_fields = (
        'farm_name',
        'user__username',
        'farm_location',
    )