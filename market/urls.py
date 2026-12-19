from django.urls import path
from . import views

urlpatterns = [
    path('', views.market_price_list, name='market_price_list'),
    path('add/', views.add_market_price, name='add_market_price'),
]