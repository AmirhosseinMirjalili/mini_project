from django.shortcuts import render, redirect, get_object_or_404
from .models import Category, Product
from .forms import ProductForm, EditProductForm

def category(request):
    categories = Category.objects.all()
    return render(request, 'inc/base.html', {'categories': categories})


def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)
    return render(request, 'product/product_detail.html', {
        'product': product
    })


def add_product(request):
    template_name = 'product/add_product.html'

    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home:home')
    else:
        form = ProductForm()
    return render(request, template_name, {'form': form})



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

def search_product(request):
    query = request.GET.get('q')
    product = []
    if query:
        product = Product.objects.filter(name__icontains=query)
    return render(request, 'product/search.html', {'product': product, 'query': query})