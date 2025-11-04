from django.urls import path
from . import views

urlpatterns = [
    path('', views.benefit_list, name='benefit_list'),
    path('apply/<str:benefit_type>/', views.apply_benefit, name='apply_benefit'),
    path('admin/', views.admin_benefits, name='admin_benefits'),
    path('admin/update/<int:benefit_id>/', views.update_benefit, name='update_benefit'),
]

