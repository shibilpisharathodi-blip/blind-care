from django.conf.urls import url
from awareness import views


urlpatterns = [
    url('awareness/',views.awareness),
    url('view/',views.view),



]