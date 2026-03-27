from django.urls import path
from . import views

urlpatterns = [
    # Home page: http://127.0.0.1:8000/
    path('', views.home, name='home'),
    
    # Greeting page: http://127.0.0.1:8000/greet/YourName/
    path('greet/<str:name>/', views.greeting, name='greeting'),
]