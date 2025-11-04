from django.urls import path
from . import views

urlpatterns = [
    path('', views.content_list, name='content_list'),
    path('<int:content_id>/', views.content_detail, name='content_detail'),
    path('admin/', views.admin_content, name='admin_content'),
    path('admin/add/', views.add_content, name='add_content'),
    path('admin/update/<int:content_id>/', views.update_content, name='update_content'),
    path('admin/delete/<int:content_id>/', views.delete_content, name='delete_content'),
    path('feedback/submit/', views.submit_feedback, name='submit_feedback'),
    path('feedback/submitted/', views.feedback_submitted, name='feedback_submitted'),
    path('feedback/admin/', views.admin_feedback, name='admin_feedback'),
    path('feedback/admin/update/<int:feedback_id>/', views.update_feedback, name='update_feedback'),
]

