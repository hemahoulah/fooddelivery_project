from django.urls import path
from . import views
app_name = 'driver'
urlpatterns = [
    path('dashboard/', views.driver_dashboard, name='dashboard'),
]
