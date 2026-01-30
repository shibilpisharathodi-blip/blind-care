from django.conf.urls import url
from friend import views

urlpatterns =[
    url('friends/',views.friend),
    url('asdf/',views.viewfriends().as_view()),
]