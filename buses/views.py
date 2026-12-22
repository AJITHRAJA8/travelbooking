from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def bus_welcome(request):
    return HttpResponse('<center><h1>Welcome to Bus Booking service!</center></h1>')

def bus_home(request):
    return render(request,'bus.html')

