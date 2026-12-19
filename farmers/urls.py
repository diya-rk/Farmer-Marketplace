
from django.urls import path
from . import views

urlpatterns = [
    path('profile/', views.farmer_profile, name='farmer_profile'),
]
