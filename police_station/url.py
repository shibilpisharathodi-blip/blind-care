from django.conf.urls import url
from police_station import views

urlpatterns =[
    url('police_station/',views.police_station),
    url('view/',views.view),


]