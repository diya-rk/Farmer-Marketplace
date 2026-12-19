
from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_product, name='add_product'),
    path('my-products/', views.view_products, name='view_products'),
    path(
    'update/<int:product_id>/',
    views.update_product,
    name='update_product'
),
path(
    'delete/<int:product_id>/',
    views.delete_product,
    name='delete_product'
),

path('marketplace/', views.marketplace, name='marketplace'),

path(
    'detail/<int:product_id>/',
    views.product_detail,
    name='product_detail'
),

path(
    'add-to-cart/<int:product_id>/',
    views.add_to_cart,
    name='add_to_cart'
),
]
