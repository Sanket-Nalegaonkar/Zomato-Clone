from django.urls import path
from . import views

urlpatterns = [
    path('', views.user_login, name='login'),          # Show login on start
    path('home/', views.home, name='home'),            # Dashboard after login
    path('register/', views.register, name='register'),
    path('logout/', views.user_logout, name='logout'),
    path('cart/', views.view_cart, name='view_cart'),
    path('remove-from-cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('add-to-cart/<int:food_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.view_cart, name='view_cart'),
    path('remove-from-cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
]





