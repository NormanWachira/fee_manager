from django.urls import path
from . import views
from django.contrib.auth import views as auth_views # Import Django's login/logout views

urlpatterns = [
    path('', views.home, name='home'),
    # This uses Django's built-in login logic but our custom template
    path('login/', auth_views.LoginView.as_view(template_name='fees/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('dashboard/<str:admission_number>/', views.parent_dashboard, name='parent_dashboard'),
    path('statement/<str:admission_number>/', views.print_statement, name='print_statement'),
]