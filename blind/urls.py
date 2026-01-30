"""blind URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf.urls import url,include
from temp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    url('alert/',include('alert.url')),
    url('awareness/',include('awareness.url')),
    url('blind_person/',include('blind_person.url')),
    url('complaint/',include('complaint.url')),
    url('criminal_details/',include('criminal_details.url')),
    url('emergency_no/',include('emergency_no.url')),
    url('family/',include('family.url')),
    url('instructions/',include('instructions.url')),
    url('login/',include('login.url')),
    url('police_station/',include('police_station.url')),
    url('service/',include('service.url')),
    url('tract_blind/',include('track_blind.url')),
    url('user/',include('user.url')),
    url('friend/',include('friend.url')),
    url('temp/',include('temp.url')),
    url('track/',include('tracking.url')),
    url('$',views.home)



]



