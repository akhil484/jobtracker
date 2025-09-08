from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request,'home/home.html')

def view_dashboard(request):
    return render(request,'user/dashboard.html',{})
