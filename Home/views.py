from django.shortcuts import render
from django.views import View
from product.ORM import *


class HomeView(View):
    def get(self, request):
        products = get_product()

        return render(request, 'home/home.html', {
            'products': products,
        })

    def post(self, request):
        products = get_product()

        return render(request, 'home/home.html', {
            'products': products,
        })
