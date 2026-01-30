from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'temp/home.html')

def police_station(request):
    return render(request,'temp/police_station.html')

def user(request):
    return render(request,'temp/user.html')

def homebase(request):
    return render(request,'temp/homebase.html')