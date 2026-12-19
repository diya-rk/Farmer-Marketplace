
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction

from .models import CartItem, Order, OrderItem
from accounts.models import UserProfile


@login_required
def view_cart(request):

    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'customer':
        return redirect('dashboard')

    cart_items = CartItem.objects.filter(
        customer=request.user
    ).select_related('product')

    total = sum(
        item.subtotal() for item in cart_items
    )

    return render(
        request,
        'orders/cart.html',
        {
            'cart_items': cart_items,
            'total': total,
        }
    )


@login_required
def update_cart(request, item_id):

    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'customer':
        return redirect('dashboard')

    cart_item = get_object_or_404(
        CartItem,
        id=item_id,
        customer=request.user
    )

    if request.method == 'POST':

        quantity = int(request.POST.get('quantity', 1))

        if quantity > 0 and quantity <= cart_item.product.quantity:
            cart_item.quantity = quantity
            cart_item.save()

            messages.success(
                request,
                'Cart quantity updated successfully!'
            )

        else:
            messages.error(
                request,
                'Invalid quantity or insufficient stock!'
            )

    return redirect('view_cart')

@login_required
def remove_from_cart(request, item_id):
    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'customer':
        return redirect('dashboard')

    cart_item = get_object_or_404(
        CartItem, id=item_id, customer=request.user
    )

    if request.method == 'POST':
        cart_item.delete()
        messages.success(request, 'Product removed from cart!')

    return redirect('view_cart')

@login_required
def checkout(request):
    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'customer':
        return redirect('dashboard')

    cart_items = CartItem.objects.filter(
        customer=request.user
    ).select_related('product')

    if not cart_items.exists():
        messages.error(request, 'Your cart is empty!')
        return redirect('view_cart')

    total = sum(item.subtotal() for item in cart_items)

    if request.method == 'POST':
        delivery_address = request.POST.get('delivery_address', '').strip()

        if not delivery_address:
            messages.error(request, 'Please enter your delivery address.')
            return render(request, 'orders/checkout.html', {
                'cart_items': cart_items,
                'total': total
            })

        with transaction.atomic():
            for item in cart_items:
                product = item.product

                if item.quantity > product.quantity:
                    messages.error(
                        request,
                        f'Insufficient stock for {product.name}.'
                    )
                    return redirect('view_cart')

            order = Order.objects.create(
                customer=request.user,
                total_amount=total,
                delivery_address=delivery_address
            )

            for item in cart_items:
                product = item.product

                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=item.quantity,
                    price=product.price
                )

                product.quantity -= item.quantity
                product.save()

            cart_items.delete()

        messages.success(request, 'Your order has been placed successfully!')
        return redirect('order_history')

    return render(request, 'orders/checkout.html', {
        'cart_items': cart_items,
        'total': total
    })

@login_required
def order_history(request):
    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'customer':
        return redirect('dashboard')

    orders = Order.objects.filter(
        customer=request.user
    ).order_by('-ordered_at')

    return render(
        request,
        'orders/order_history.html',
        {'orders': orders}
    )

@login_required
def farmer_orders(request):
    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'farmer':
        return redirect('dashboard')

    orders = Order.objects.filter(
        items__product__farmer=request.user
    ).distinct().order_by('-ordered_at')

    return render(
        request,
        'orders/farmer_orders.html',
        {'orders': orders}
    )

@login_required
def update_order_status(request, order_id):
    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'farmer':
        return redirect('dashboard')

    order = get_object_or_404(
        Order,
        id=order_id,
        items__product__farmer=request.user
    )

    if request.method == 'POST':
        new_status = request.POST.get('status')

        valid_statuses = [
            'pending',
            'accepted',
            'shipped',
            'delivered',
            'cancelled'
        ]

        if new_status in valid_statuses:
            order.status = new_status
            order.save()
            messages.success(request, 'Order status updated successfully!')
        else:
            messages.error(request, 'Invalid order status!')

    return redirect('farmer_orders')