
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('analysis/<int:pk>/', views.analysis_detail, name='analysis_detail'),
    path('contact/', views.contact, name='contact'),

    # Trading Journal
    path('journal/', views.trading_journal, name='trading_journal'),
    path(
    'login/',
    auth_views.LoginView.as_view(template_name='login.html'),
    name='login'
),

path(
    'logout/',
    auth_views.LogoutView.as_view(),
    name='logout'
),
]
