from django.urls import path
from . import views
app_name = 'adminpanel'
urlpatterns = [
    path('dashboard/', views.admin_dashboard, name='dashboard'),
]
