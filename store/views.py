from django.shortcuts import render, redirect
from .models import Product, Order
from django.contrib.auth.decorators import login_required

def shop(request):
    min_price = request.GET.get('min')
    max_price = request.GET.get('max')

    products = Product.objects.all()

    if min_price and max_price:
        products = products.filter(price__gte=min_price, price__lte=max_price)

    return render(request, 'shop.html', {'products': products})


def product_detail(request, id):
    product = Product.objects.get(id=id)
    return render(request, 'detail.html', {'product': product})


def add_to_cart(request, id):
    cart = request.session.get('cart', [])
    cart.append(id)
    request.session['cart'] = cart
    return redirect('cart')


def cart(request):
    cart = request.session.get('cart', [])
    products = Product.objects.filter(id__in=cart)
    return render(request, 'cart.html', {'products': products})


@login_required
def order(request, id):
    product = Product.objects.get(id=id)
    Order.objects.create(user=request.user, product=product)
    return redirect('shop')

