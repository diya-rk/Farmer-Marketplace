from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages

from .models import MarketPrice
from .forms import MarketPriceForm


@login_required
def market_price_list(request):

    prices = MarketPrice.objects.all().order_by('-updated_at')

    search_query = request.GET.get('search', '')
    selected_category = request.GET.get('category', '')

    if search_query:
        prices = prices.filter(crop_name__icontains=search_query)

    if selected_category:
        prices = prices.filter(category=selected_category)

    return render(
        request,
        'market/market_price_list.html',
        {
            'prices': prices,
            'search_query': search_query,
            'selected_category': selected_category,
            'categories': MarketPrice.CATEGORY_CHOICES,
        }
    )


@staff_member_required
def add_market_price(request):

    if request.method == 'POST':
        form = MarketPriceForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Market price added successfully!'
            )
            return redirect('market_price_list')

    else:
        form = MarketPriceForm()

    return render(
        request,
        'market/add_market_price.html',
        {'form': form}
    )