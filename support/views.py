from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages

from .models import SupportInformation
from .forms import SupportInformationForm
from django.db.models import Q


@login_required
def support_list(request):
    information = SupportInformation.objects.all().order_by('-created_at')

    search_query = request.GET.get('search', '')
    selected_category = request.GET.get('category', '')

    if search_query:
        information = information.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    if selected_category:
        information = information.filter(category=selected_category)

    return render(
        request,
        'support/support_list.html',
        {
            'information': information,
            'search_query': search_query,
            'selected_category': selected_category,
            'categories': SupportInformation.CATEGORY_CHOICES,
        }
    )


@staff_member_required
def add_support(request):
    if request.method == 'POST':
        form = SupportInformationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Support information added successfully!'
            )
            return redirect('support_list')
    else:
        form = SupportInformationForm()

    return render(
        request,
        'support/add_support.html',
        {'form': form}
    )