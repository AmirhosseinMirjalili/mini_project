from django.shortcuts import render
from django.views import View
from product.ORM import *


class HomeView(View):
    def get(self, request):
        products = get_product()
        products_name = get_product_name()
        products_price = get_product_price()
        products_img = get_product_image_url()
        products_discount = get_product_discount()
        products_description = get_product_description()
        return render(request, 'home/home.html',{
            'products_name': products_name,
            'products_price': products_price,
            'products_discount': products_discount,
            'products_description': products_description,
            'products' : products,
            'products_img': products_img,
        })

    def post(self, request):
        pass
