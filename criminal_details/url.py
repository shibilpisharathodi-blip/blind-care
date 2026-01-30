from django.conf.urls import url
from criminal_details import views

urlpatterns =[
    url('criminal_details/',views.criminal_details),
    url('view/',views.view),


]