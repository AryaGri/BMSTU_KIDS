from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User


class UserRegistrationForm(UserCreationForm):
    role = forms.ChoiceField(
        choices=[
            (User.Role.STUDENT, 'Ученик'),
            (User.Role.SCHOOL_TEACHER, 'Учитель (школа)'),
            (User.Role.PARENT, 'Родитель'),
        ],
        label='Роль',
    )

    class Meta:
        model = User
        fields = ('username', 'email', 'role', 'password1', 'password2')


class AdminUserCreationForm(UserCreationForm):
    """Форма создания пользователя администратором — только преподаватель и админ."""
    role = forms.ChoiceField(
        choices=[
            (User.Role.UNIVERSITY_TEACHER, 'Преподаватель (университет)'),
            (User.Role.ADMIN, 'Администратор'),
        ],
        label='Роль',
    )

    class Meta:
        model = User
        fields = ('username', 'email', 'role', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        if user.role == User.Role.ADMIN:
            user.is_staff = True
        if commit:
            user.save()
        return user


class UserEditForm(forms.ModelForm):
    """Форма редактирования пользователя администратором."""

    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'role', 'is_active', 'is_staff')

    def save(self, commit=True):
        user = super().save(commit=False)
        if user.role == User.Role.ADMIN:
            user.is_staff = True
        if commit:
            user.save()
        return user
