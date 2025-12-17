from django.urls import path
from . import views

app_name = 'restaurant'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('menu/', views.menu_manage, name='menu_manage'),
]
