from django.contrib import admin
from .models import SupportInformation


@admin.register(SupportInformation)
class SupportInformationAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'category',
        'created_at',
    )

    list_filter = ('category', 'created_at')

    search_fields = ('title', 'description')