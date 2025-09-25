from django.contrib import admin
from django.urls import path
from dashboard_base import views

urlpatterns = [
    path('sidebar/', views.dashboard, name='sidebar'),  
]