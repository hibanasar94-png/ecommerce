from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q
from .models import Category, Product, Order, OrderItem
import json

def home(request):
    categories = Category.objects.all()
    featured = Product.objects.filter(is_featured=True)[:8]
    on_sale = Product.objects.filter(is_on_sale=True)[:4]
    return render(request, 'store/home.html', {
        'categories': categories,
        'featured': featured,
        'on_sale': on_sale,
    })

def product_list(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    category_slug = request.GET.get('category')
    search = request.GET.get('q', '')
    selected_category = None

    if category_slug:
        selected_category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=selected_category)
    if search:
        products = products.filter(Q(name__icontains=search) | Q(description__icontains=search))

    return render(request, 'store/products.html', {
        'products': products,
        'categories': categories,
        'selected_category': selected_category,
        'search': search,
    })

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    related = Product.objects.filter(category=product.category).exclude(id=product.id)[:4]
    return render(request, 'store/product_detail.html', {'product': product, 'related': related})

def cart(request):
    cart_data = request.session.get('cart', {})
    cart_items = []
    total = 0
    for pid, qty in cart_data.items():
        try:
            p = Product.objects.get(id=int(pid))
            subtotal = p.price * qty
            total += subtotal
            cart_items.append({'product': p, 'quantity': qty, 'subtotal': subtotal})
        except Product.DoesNotExist:
            pass
    return render(request, 'store/cart.html', {'cart_items': cart_items, 'total': total})

def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    key = str(product_id)
    cart[key] = cart.get(key, 0) + 1
    request.session['cart'] = cart
    messages.success(request, 'Item added to cart!')
    return redirect(request.META.get('HTTP_REFERER', 'home'))

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart.pop(str(product_id), None)
    request.session['cart'] = cart
    return redirect('cart')

def update_cart(request, product_id):
    qty = int(request.POST.get('quantity', 1))
    cart = request.session.get('cart', {})
    if qty > 0:
        cart[str(product_id)] = qty
    else:
        cart.pop(str(product_id), None)
    request.session['cart'] = cart
    return redirect('cart')

def checkout(request):
    cart_data = request.session.get('cart', {})
    if not cart_data:
        return redirect('cart')
    cart_items = []
    total = 0
    for pid, qty in cart_data.items():
        try:
            p = Product.objects.get(id=int(pid))
            subtotal = p.price * qty
            total += subtotal
            cart_items.append({'product': p, 'quantity': qty, 'subtotal': subtotal})
        except Product.DoesNotExist:
            pass

    if request.method == 'POST':
        order = Order.objects.create(
            customer_name=request.POST['name'],
            customer_email=request.POST['email'],
            customer_phone=request.POST['phone'],
            address=request.POST['address'],
            total_amount=total,
        )
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item['product'],
                quantity=item['quantity'],
                price=item['product'].price,
            )
        request.session['cart'] = {}
        messages.success(request, f'Order #{order.id} placed successfully!')
        return redirect('order_success', order_id=order.id)

    return render(request, 'store/checkout.html', {'cart_items': cart_items, 'total': total})

def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'store/order_success.html', {'order': order})

def about(request):
    return render(request, 'store/about.html')
