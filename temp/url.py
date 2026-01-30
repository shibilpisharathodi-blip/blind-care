from django.conf.urls import url
from temp import views

urlpatterns=[
    url('home/',views.home),
    url('police_station/',views.police_station),
    url('user/',views.user),
    url('homebase/', views.homebase),
]