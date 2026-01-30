from django.http import HttpResponse
from django.shortcuts import render
from blind_person.models import Blind

# Create your views here.


def near(request,idd):
    obj=Blind.objects.get(blind_id=idd)
    context={
        'lat':obj.latitude,
        'lon':obj.longitude
    }
    return render(request, 'tracking/nearby.html', context)


from rest_framework.views import APIView,Response
from tracking.serializers import android_serialiser

class track(APIView):
    def post(self,request):
        objs=Blind.objects.filter(blind_no=request.data['cno'])
        if len(objs)>0:
            obj=objs[0]
        else:
            obj=Blind()
        obj.blind_no=request.data['cno']
        obj.latitude=request.data['lat']
        obj.longitude=request.data['lon']
        obj.save()
        return HttpResponse('yes')

