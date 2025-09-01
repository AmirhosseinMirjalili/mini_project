from .models import *

def get_category():
    category = Category.objects.all()
    return category

def get_product():
    product = Product.objects.all()
    return product

def get_product_name(id, name):
    product_name = Product.objects.get(id= id, name = name)
    return product_name

def get_product_price(id, price):
    product_price = Product.objects.get(id = id, price = price)
    return product_price


def get_product_description(id, description):
    product_description = Product.objects.get(id = id, description = description)
    return product_description

def get_product_image_url(id, image_url):
    product_image_url = Product.objects.get(id = id, image_url = image_url)
    return product_image_url

def get_product_discount(id, discount):
    product_discount = Product.objects.get(id = id, discount = discount)
    return product_discount
