
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import FarmerDetails
from .forms import FarmerDetailsForm
from accounts.models import UserProfile


@login_required
def farmer_profile(request):

    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'farmer':
        return redirect('dashboard')

    farmer = FarmerDetails.objects.filter(
        user=request.user
    ).first()

    if farmer is None:
        farmer = FarmerDetails(user=request.user)

    if request.method == 'POST':
        form = FarmerDetailsForm(
            request.POST,
            instance=farmer
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Farmer profile saved successfully!'
            )
            return redirect('farmer_profile')

    else:
        form = FarmerDetailsForm(instance=farmer)

    return render(
        request,
        'farmers/farmer_profile.html',
        {'form': form}
    )
