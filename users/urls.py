from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('users/create/', views.user_create, name='user_create'),
    path('users/<int:pk>/edit/', views.user_edit, name='user_edit'),
    path('users/<int:pk>/', views.user_detail, name='user_detail'),
    path('users/', views.user_list, name='user_list'),
    path('accounts/logout/', views.logout_view, name='logout'),
]
