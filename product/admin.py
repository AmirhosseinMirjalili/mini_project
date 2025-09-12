from django.contrib import admin
from .models import *

class ProductAdmin(admin.ModelAdmin):
    admin.site.register(Product)

class CategoryAdmin(admin.ModelAdmin):
    admin.site.register(Category)

