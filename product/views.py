from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .forms import ProductForm, EditProductForm

def category(request):
    categories = Category.objects.all()
    return render(request, 'inc/base.html', {'categories': categories})


def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)
    return render(request, 'product/product_detail.html', {
        'product': product
    })


def add_product(request, product_id):
    product = Product.objects.get(id=product_id)
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            Product.objects.create(product=product, **form.cleaned_data)
            form.save()
            return redirect('home', id=product_id)
        form = ProductForm()
    return render(request, 'product/add_product.html', {
        'form': form,
        'product': product,
    })


def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        form = EditProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product:product_detail', product_id=product.id)
    else:
        form = EditProductForm(instance=product)

    return render(request, 'product/edit_product.html', {'form': form, 'product': product})


def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        product.delete()
        return redirect('home:home')

    return redirect('home:home')