from django.urls import path
from . import views

urlpatterns = [
    path('',              views.home,        name='home'),
    path('chef/<int:pk>/', views.chef_detail, name='chef_detail'),
    path('become-chef/',   views.become_chef, name='become_chef'),
    path('edit-chef/',     views.edit_chef,   name='edit_chef'),
]
