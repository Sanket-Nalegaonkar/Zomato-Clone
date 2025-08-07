from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm
from .models import FoodItem, Order, OrderItem
from django.db.models import Sum
from django.http import JsonResponse

from django.shortcuts import redirect, get_object_or_404
from .models import FoodItem, Cart
from django.contrib.auth.decorators import login_required
from django.contrib import messages



def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully. Please log in.')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'user/register.html', {'form': form})


def user_login(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'user/login.html')

from .models import Category, Restaurant, FoodItem

@login_required
def home(request):
    categories = Category.objects.all()
    restaurants = Restaurant.objects.all()
    food_items = FoodItem.objects.filter(is_available=True)

    context = {
        'categories': categories,
        'restaurants': restaurants,
        'food_items': food_items
    }
    return render(request, 'user/home.html', context)


def user_logout(request):
    logout(request)
    return redirect('login')




@login_required
def add_to_cart(request, food_id):
    food = get_object_or_404(FoodItem, id=food_id)
    quantity = int(request.POST.get('quantity', 1))

    # Check if item already in cart
    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        food_item=food,
        defaults={'quantity': quantity}
    )

    if not created:
        cart_item.quantity += quantity
        cart_item.save()

    messages.success(request, f"{food.name} added to your cart!")
    return redirect('home')  # or wherever you want to redirect


@login_required
def view_cart(request):
    cart_items = Cart.objects.filter(user=request.user)
    total_price = sum(item.food_item.price * item.quantity for item in cart_items)

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total_price': total_price
    })


@login_required
def remove_from_cart(request, item_id):
    order_item = OrderItem.objects.get(id=item_id, order__user=request.user, order__status='Pending')
    order_item.delete()

    # Update total
    order = order_item.order
    total = sum(item.subtotal() for item in order.order_items.all())
    order.total_amount = total
    order.save()

    return redirect('view_cart')


from django.views.decorators.http import require_POST

@require_POST
@login_required
def remove_from_cart(request, item_id):
    Cart.objects.filter(id=item_id, user=request.user).delete()
    return redirect('view_cart')