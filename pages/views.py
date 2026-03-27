from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    """Simple view that returns Hello World text"""
    return HttpResponse("<h1>Hello World from Django!</h1><p>Welcome to my first Django app!</p>")

def greeting(request, name):
    """View that shows a personalized greeting using a template"""
    return render(request, 'pages/greeting.html', {'name': name})