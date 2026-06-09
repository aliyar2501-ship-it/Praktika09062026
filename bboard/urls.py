from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('<int:pk>/', views.detail, name='detail'),
    path('api/users/active/', views.active_users_api, name='active_users_api'),
    path('users/', views.show_users, name='show_users'),
]