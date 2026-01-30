from django.conf.urls import url
from service import views

urlpatterns =[
    url('service/',views.service),
    url('view/',views.view),

]