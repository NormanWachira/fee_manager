from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.choose_login, name='choose_login'),
    path('', views.home, name='home'),  # homepage
    path('student/<str:admission_number>/', views.parent_dashboard, name='parent_dashboard'),
    path('print/<str:admission_number>/', views.print_statement, name='print_statement'),
    path('chatbot/', views.chatbot, name='chatbot'),
]
