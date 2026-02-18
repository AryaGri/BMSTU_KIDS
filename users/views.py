from django.contrib.auth import login
from django.shortcuts import redirect, render

from .decorators import admin_required
from .forms import AdminUserCreationForm, UserRegistrationForm
from .models import User


def register(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserRegistrationForm()

    return render(request, 'users/register.html', {'form': form})


def home(request):
    return render(request, 'users/home.html')


@admin_required
def user_list(request):
    users = User.objects.all().order_by('-date_joined')
    return render(request, 'users/user_list.html', {'users': users})


@admin_required
def user_create(request):
    if request.method == 'POST':
        form = AdminUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('user_list')
    else:
        form = AdminUserCreationForm()

    return render(request, 'users/user_create.html', {'form': form})
