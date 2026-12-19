
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Product
from .forms import ProductForm
from accounts.models import UserProfile


@login_required
def add_product(request):

    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'farmer':
        return redirect('dashboard')

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)

        if form.is_valid():
            product = form.save(commit=False)
            product.farmer = request.user
            product.save()

            messages.success(
                request,
                'Product added successfully!'
            )

            return redirect('add_product')

    else:
        form = ProductForm()

    return render(
        request,
        'products/add_product.html',
        {'form': form}
    )


@login_required
def view_products(request):

    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'farmer':
        return redirect('dashboard')

    products = Product.objects.filter(
        farmer=request.user
    ).order_by('-created_at')

    return render(
        request,
        'products/view_products.html',
        {'products': products}
    )


@login_required
def update_product(request, product_id):

    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'farmer':
        return redirect('dashboard')

    product = get_object_or_404(
        Product,
        id=product_id,
        farmer=request.user
    )

    if request.method == 'POST':
        form = ProductForm(
            request.POST,
            request.FILES,
            instance=product
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Product updated successfully!'
            )

            return redirect('view_products')

    else:
        form = ProductForm(instance=product)

    return render(
        request,
        'products/update_product.html',
        {'form': form, 'product': product}
    )

@login_required
def delete_product(request, product_id):

    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'farmer':
        return redirect('dashboard')

    product = get_object_or_404(
        Product,
        id=product_id,
        farmer=request.user
    )

    if request.method == 'POST':
        product.delete()

        messages.success(
            request,
            'Product deleted successfully!'
        )

        return redirect('view_products')

    return render(
        request,
        'products/delete_product.html',
        {'product': product}
    )


@login_required
def marketplace(request):

    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'customer':
        return redirect('dashboard')

    products = Product.objects.all().order_by('-created_at')

    search_query = request.GET.get('search', '')
    category = request.GET.get('category', '')

    if search_query:
        products = products.filter(name__icontains=search_query)

    if category:
        products = products.filter(category=category)

    return render(
        request,
        'products/marketplace.html',
        {
            'products': products,
            'search_query': search_query,
            'selected_category': category,
            'categories': Product.CATEGORY_CHOICES,
        }
    )


@login_required
def product_detail(request, product_id):

    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'customer':
        return redirect('dashboard')

    product = get_object_or_404(Product, id=product_id)

    farmer_details = None

    from farmers.models import FarmerDetails

    farmer_details = FarmerDetails.objects.filter(
        user=product.farmer
    ).first()

    return render(
        request,
        'products/product_detail.html',
        {
            'product': product,
            'farmer_details': farmer_details,
        }
    )


@login_required
def add_to_cart(request, product_id):

    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'customer':
        return redirect('dashboard')

    product = get_object_or_404(Product, id=product_id)

    from orders.models import CartItem

    if request.method == 'POST':

        cart_item = CartItem.objects.filter(
            customer=request.user,
            product=product
        ).first()

        if cart_item:
            cart_item.quantity += 1
            cart_item.save()
        else:
            CartItem.objects.create(
                customer=request.user,
                product=product,
                quantity=1
            )

        messages.success(
            request,
            'Product added to cart successfully!'
        )

        return redirect('marketplace')

    return redirect('product_detail', product_id=product.id)
