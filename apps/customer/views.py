from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm, LoginForm
from .models import Restaurant, Dish, Order, OrderItem, Address
from django.contrib import messages

def home(request):
    featured = Restaurant.objects.all()[:6]
    return render(request, 'customer/home.html', {'featured': featured})

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)
            return redirect('customer:home')
    else:
        form = RegisterForm()
    return render(request, 'customer/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(username=form.cleaned_data['username'], password=form.cleaned_data['password'])
            if user:
                login(request, user)
                return redirect('customer:home')
            messages.error(request, 'Identifiants invalides')
    else:
        form = LoginForm()
    return render(request, 'customer/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('customer:home')

def restaurants_list(request):
    q = request.GET.get('q','')
    restaurants = Restaurant.objects.filter(name__icontains=q)
    return render(request, 'customer/restaurants_list.html', {'restaurants': restaurants})

def restaurant_detail(request, pk):
    resto = get_object_or_404(Restaurant, pk=pk)
    if request.method == 'POST':
        dish_id = int(request.POST.get('dish_id'))
        qty = int(request.POST.get('qty',1))
        cart = request.session.get('cart', {})
        cart_item = cart.get(str(dish_id), {'qty':0})
        cart_item['qty'] += qty
        cart_item['dish'] = dish_id
        cart[str(dish_id)] = cart_item
        request.session['cart'] = cart
        messages.success(request, 'Ajouté au panier')
        return redirect('customer:cart')
    return render(request, 'customer/restaurant_detail.html', {'restaurant': resto})

@login_required
def cart_view(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0
    from .models import Dish
    for dish_id, data in cart.items():
        dish = Dish.objects.get(pk=int(dish_id))
        qty = data['qty']
        line = {'dish': dish, 'qty': qty, 'line_total': dish.price * qty}
        total += dish.price * qty
        items.append(line)
    return render(request, 'customer/cart.html', {'items': items, 'total': total})

@login_required
def checkout_view(request):
    cart = request.session.get('cart', {})
    if not cart:
        messages.error(request, 'Panier vide')
        return redirect('customer:home')
    address, _ = Address.objects.get_or_create(user=request.user, label='Default', defaults={'address':'Adresse par défaut'})
    from .models import Dish
    first_dish = Dish.objects.get(pk=int(next(iter(cart))))
    order = Order.objects.create(user=request.user, restaurant=first_dish.restaurant, address=address, total=0)
    total = 0
    for dish_id, data in cart.items():
        dish = Dish.objects.get(pk=int(dish_id))
        qty = data['qty']
        OrderItem.objects.create(order=order, dish=dish, quantity=qty, price=dish.price)
        total += dish.price * qty
    order.total = total
    order.save()
    request.session['cart'] = {}
    messages.success(request, 'Commande passée')
    return redirect('customer:order_tracking', pk=order.pk)

@login_required
def order_tracking(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, 'customer/order_tracking.html', {'order': order})
