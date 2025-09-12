from django.urls import path
from .views import *

app_name = 'product'
urlpatterns = [
    path('product_detail/<int:product_id>/', product_detail, name='product_detail'),
    path('add_product/', add_product, name='add_product'),
    path('edit_product/<int:product_id>', edit_product, name='edit_product'),
    path('delete_product/<int:product_id>/', delete_product, name='delete_product'),
    path('search_product/', search_product, name='search_product'),
]