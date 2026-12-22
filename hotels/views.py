from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def hotel_welcome(request):
    return HttpResponse('<center><h1>Welcome to our Hotel Booking Service</center></h1>')

def hotel_home(request):
    return render(request,'hotel.html')