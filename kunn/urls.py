from django.contrib import admin
from django.urls import path,include 
from . import views

urlpatterns = [
    path('',views.index),
    path('login/',views.login,name='Login_User'),
    path('register/',views.register,name='User_Register'),
]