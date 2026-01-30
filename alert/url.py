from django.conf.urls import url
from alert import views

urlpatterns=[
    url('view/',views.view_alert),


]