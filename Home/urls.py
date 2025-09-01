from django.urls import path
from .views import *

name = 'home'

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
]