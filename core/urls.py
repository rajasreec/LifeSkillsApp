from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('complete-challenge/', views.complete_challenge, name='complete_challenge'),
    path('check-answer/', views.check_answer, name='check_answer'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    path('logout/', views.user_logout, name='logout'),
]