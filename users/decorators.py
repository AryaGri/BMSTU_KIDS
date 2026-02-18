from functools import wraps

from django.shortcuts import redirect


def admin_required(view_func):
    """Доступ только для администраторов (суперпользователь или роль admin)."""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if not (request.user.is_superuser or
                (request.user.role == 'admin' and request.user.is_staff)):
            return redirect('home')
        return view_func(request, *args, **kwargs)
    return wrapper
