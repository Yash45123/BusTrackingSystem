from django.urls import path
from . import views

urlpatterns = [
    path('view_route/', views.route_list, name='route_list'),
    path(' ', views.add_route, name='add_route'),
]