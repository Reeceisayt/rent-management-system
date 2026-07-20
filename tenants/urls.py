from django.urls import path
from . import views

urlpatterns = [
    path('', views.tenant_list, name='tenant_list'),
    path('add/', views.tenant_create, name='tenant_create'),
    path('edit/<int:pk>/', views.tenant_update, name='tenant_update'),
    path('delete/<int:pk>/', views.tenant_delete, name='tenant_delete'),
    path('set-rent/', views.set_rent_all, name='set_rent_all'),
]