from django.urls import path
from . import views

urlpatterns = [
    path('', views.pass_list, name='pass_list'),
    path('apply/', views.apply_pass, name='apply_pass'),
]