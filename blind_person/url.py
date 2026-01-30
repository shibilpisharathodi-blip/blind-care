from django.conf.urls import url
from blind_person import views

urlpatterns =[
    url('blind_person/',views.blind_person),
    url('view/', views.view),


]