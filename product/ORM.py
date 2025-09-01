from .models import *

def get_category():
    category = Category.objects.all()
    return category

def get_product():
    product = Product.objects.all()
    return product
