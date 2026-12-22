from django.urls import path
from hotels.views import *
app_name = 'hotel'

urlpatterns=[
    path('hotelwelcome/',hotel_welcome,name='hotel_welcome'),
    path('hotelhome/',hotel_home,name='hotel_home')
]
