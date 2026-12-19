from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import F
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .cart import Cart
from .forms import CheckoutForm, RegisterForm
from .models import Order, OrderItem, Product


def product_list(request):
    q = request.GET.get('q', '').strip()
    products = Product.objects.all()
    if q:
        products = products.filter(name__icontains=q)
    return render(request, 'store/product_list.html', {'products': products, 'q': q})


def product_detail(request, pk):
    return render(request, 'store/product_detail.html', {'product': get_object_or_404(Product, pk=pk)})


def _qty(request, default=1):
    try:
        return int(request.POST.get('quantity', default))
    except ValueError:
        return default


@require_POST
def cart_add(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart = Cart(request)
    cart.add(product.pk, max(1, _qty(request)))
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'count': len(cart), 'name': product.name})
    messages.success(request, f'{product.name} added to cart.')
    return redirect('cart')


@require_POST
def cart_update(request, pk):
    Cart(request).set(pk, _qty(request, 0))
    return redirect('cart')


def cart_view(request):
    cart = Cart(request)
    return render(request, 'store/cart.html', {'items': list(cart.items()), 'total': cart.total()})


@login_required
def checkout(request):
    cart = Cart(request)
    items = list(cart.items())
    if not items:
        return redirect('product_list')
    form = CheckoutForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        for i in items:
            if i['product'].stock < i['quantity']:
                messages.error(request, f"Only {i['product'].stock} left of {i['product'].name}. Update your cart.")
                return redirect('cart')
        with transaction.atomic():
            order = form.save(commit=False)
            order.user = request.user
            order.total = cart.total()
            order.save()
            for i in items:
                OrderItem.objects.create(order=order, product=i['product'],
                                         price=i['product'].price, quantity=i['quantity'])
                Product.objects.filter(pk=i['product'].pk).update(stock=F('stock') - i['quantity'])
        cart.clear()
        messages.success(request, f'Order #{order.pk} placed. Thank you!')
        return redirect('order_detail', pk=order.pk)
    return render(request, 'store/checkout.html', {'form': form, 'items': items, 'total': cart.total()})


@login_required
def order_list(request):
    return render(request, 'store/order_list.html', {'orders': request.user.orders.all()})


@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, 'store/order_detail.html', {'order': order})


def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.save())
        return redirect('product_list')
    return render(request, 'store/register.html', {'form': form})
