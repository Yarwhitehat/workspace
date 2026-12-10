from django.urls import path
from storage import views

urlpatterns = [
    path('', views.index, name='index'), 
    path('detail/<int:pk>/', views.detail, name='detail'),
    path('edit/<int:pk>/', views.edit, name='edit'),
    path('manage_permissions/<int:pk>/', views.manage_permissions, name='manage_permissions'),
    path('delete/<int:pk>/', views.delete, name='delete'),
    
    ]






