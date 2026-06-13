from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('complete-challenge/', views.complete_challenge, name='complete_challenge'), # <-- Add this
]