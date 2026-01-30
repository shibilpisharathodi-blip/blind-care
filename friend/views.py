from django.shortcuts import render
from friend.models import Friends
from django.core.files.storage import FileSystemStorage
# Create your views here.
def friend(request):
    ss = request.session['u_id']
    if request.method=="POST":
        obj=Friends()
        obj.friends_name=request.POST.get('name')
        obj.phone_no=request.POST.get('phonenumber')
        myfile = request.FILES['image']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name,myfile)
        obj.image = myfile.name
        obj.user_id=ss
        obj.save()
    return render(request,'friend/friend.html')


from rest_framework.views import APIView,Response
from .serializers import android_serializer
class viewfriends(APIView):
    def get(self,request):
        objs=Friends.objects.all()
        ser=android_serializer(objs,many=True)
        return Response(ser.data)