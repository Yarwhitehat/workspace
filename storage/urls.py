from django.urls import path
from storage import views

urlpatterns = [
    path('', views.index, name='index'), 
    path('detail/<int:pk>/', views.detail, name='detail'),
    path('edit/<int:pk>/', views.edit, name='edit'),
    path('manage_permissions/<int:pk>/', views.manage_permissions, name='manage_permissions'),
    path('delete/<int:pk>/', views.delete, name='delete'),
    path('view/<int:pk>/', views.view_file, name='view_file'),
    path('download/<int:pk>/', views.download_file, name='download_file'),
    path('thumbnail/<int:pk>/', views.thumbnail_file, name='thumbnail_file')

    ]






