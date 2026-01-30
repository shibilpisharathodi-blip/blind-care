from django.shortcuts import render
from police_station.models import PoliceStation
from login.models import Login

# Create your views here.
def police_station(request):
    if request.method=="POST":
        obj=PoliceStation()
        obj.phone_no=request.POST.get('phone')
        obj.policestation_name=request.POST.get('name')
        obj.place=request.POST.get('Place')
        obj.email=request.POST.get('e-mail')
        obj.password=request.POST.get('password')
        obj.save()

        ob=Login()
        ob.password=obj.password
        ob.user_name=obj.email
        ob.type="police"
        ob.u_id=obj.policestation_id
        ob.save()

    return render(request,'police_station/policestation.html')


def view(request):
    obj = PoliceStation.objects.all()
    context = {
        'a': obj
    }

    return render(request,'police_station/view_policestation.html',context)
