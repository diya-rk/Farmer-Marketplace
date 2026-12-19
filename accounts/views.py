
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate ,logout
from .models import UserProfile
from django.contrib.auth.decorators import login_required


def register(request):

    if request.method == 'POST':

        full_name = request.POST.get('full_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        role = request.POST.get('role')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            return render(request, 'accounts/register.html',
                          {'error': 'Passwords do not match!'})

        if User.objects.filter(username=username).exists():
            return render(request, 'accounts/register.html',
                          {'error': 'Username already exists!'})

        if User.objects.filter(email=email).exists():
            return render(request, 'accounts/register.html',
                          {'error': 'Email already registered!'})

        if role not in ['farmer', 'customer']:
            return render(request, 'accounts/register.html',
                          {'error': 'Please select a valid role!'})

        first_name = full_name.strip().split(' ')[0]
        last_name = ' '.join(full_name.strip().split(' ')[1:])

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )

        UserProfile.objects.create(
            user=user,
            role=role,
            phone=phone,
            address=address
        )

        return redirect('login')

    return render(request, 'accounts/register.html')




def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)

            return redirect('dashboard')

        else:
            return render(
                request,
                'accounts/login.html',
                {'error': 'Invalid username or password!'}
            )

    return render(request, 'accounts/login.html')




@login_required
def dashboard(request):

    profile = UserProfile.objects.get(user=request.user)

    return render(
        request,
        'accounts/dashboard.html',
        {'profile': profile}
    )

def user_logout(request):
    logout(request)
    return redirect('login')

def home(request):
    return render(request, 'accounts/home.html')