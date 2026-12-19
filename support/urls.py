from django.urls import path
from . import views

urlpatterns = [
    path('', views.support_list, name='support_list'),
    path('add/', views.add_support, name='add_support'),
]