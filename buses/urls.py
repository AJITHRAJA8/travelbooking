from django.urls import path
from buses.views import *
app_name = 'bus_booking'

urlpatterns=[
    path('buswelcome/',bus_welcome,name='bus_welcome'),
    path('bushome/',bus_home,name='bus_home')
]