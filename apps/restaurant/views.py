from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    return render(request, 'restaurant/dashboard.html')

@login_required
def menu_manage(request):
    return render(request, 'restaurant/menu_manage.html')
