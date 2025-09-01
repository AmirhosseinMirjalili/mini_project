from django.shortcuts import render
from django.views import View
from .ORM import *


class ProductView(View):

    def get(self, request):
        products = get_product_name()
        products_price = get_product_price()
        products_img = get_product_image_url()
        products_discount = get_product_discount()
        products_description = get_product_description()

        return render(request, 'product/product.html', {
            'products': products,
            'products_price': products_price,
            'products_discount': products_discount,
            'products_description': products_description,
            'products_img': products_img,
        })

    def post(self, request):
        products = get_product_name()
        products_price = get_product_price()
        products_discount = get_product_discount()
        products_description = get_product_description()
        return render(request, 'product/product.html', {
            'products': products,
            'products_price': products_price,
            'products_discount': products_discount,
            'products_description': products_description
        })


