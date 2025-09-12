from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name','author', 'category','price', 'count', 'description', 'image']

class EditProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name','author' ,'price', 'description', 'image']


