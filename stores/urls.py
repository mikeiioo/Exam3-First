from django.urls import path
from . import views

urlpatterns = [
    path('map/', views.map_view, name='map'),
    path('api/stores/', views.store_json, name='store_json'),
    path('admin/', views.admin_stores, name='admin_stores'),
    path('admin/add/', views.add_store, name='add_store'),
    path('admin/update/<int:store_id>/', views.update_store, name='update_store'),
    path('admin/delete/<int:store_id>/', views.delete_store, name='delete_store'),
]

