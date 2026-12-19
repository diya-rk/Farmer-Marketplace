
from django.urls import path
from . import views

urlpatterns = [
    path('cart/', views.view_cart, name='view_cart'),

    path(
    'update-cart/<int:item_id>/',
    views.update_cart,
    name='update_cart'
),

path(
    'remove-from-cart/<int:item_id>/',
    views.remove_from_cart,
    name='remove_from_cart'
),

path('checkout/', views.checkout, name='checkout'),

path('order-history/', views.order_history, name='order_history'),

path('farmer-orders/', views.farmer_orders, name='farmer_orders'),

path(
    'update-order-status/<int:order_id>/',
    views.update_order_status,
    name='update_order_status'
),
]
