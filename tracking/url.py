from django.conf.urls import url
from tracking import views

urlpatterns=[
    url('near/(?P<idd>\w+)', views.near),
    url('android/',views.track.as_view())
]