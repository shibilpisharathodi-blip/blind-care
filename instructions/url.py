from django.conf.urls import url
from instructions import views

urlpatterns =[
    url('instructions/',views.instructions),
    url('view/',views.view),


]