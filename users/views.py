from django.contrib.auth import login, logout
from django.shortcuts import get_object_or_404, redirect, render

from .decorators import admin_required
from .forms import AdminUserCreationForm, UserEditForm, UserRegistrationForm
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


def logout_view(request):
    """Выход из системы. Принимает GET и POST."""
    logout(request)
    return redirect('home')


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


@admin_required
def user_detail(request, pk):
    user = get_object_or_404(User, pk=pk)
    return render(request, 'users/user_detail.html', {'profile_user': user})


@admin_required
def user_edit(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = UserEditForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('user_detail', pk=pk)
    else:
        form = UserEditForm(instance=user)

    return render(request, 'users/user_edit.html', {'form': form, 'profile_user': user})
