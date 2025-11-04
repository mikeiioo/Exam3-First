from django.urls import path
from . import views

urlpatterns = [
    path('usage-metrics/', views.usage_metrics_by_area, name='usage_metrics'),
    path('participation/', views.program_participation, name='program_participation'),
    path('effectiveness/', views.program_effectiveness, name='program_effectiveness'),
]

