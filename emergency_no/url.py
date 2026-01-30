from django.conf.urls import url
from emergency_no import views

urlpatterns =[
    url('emergency_no/',views.emergency_no),
    url('view/',views.view),


]