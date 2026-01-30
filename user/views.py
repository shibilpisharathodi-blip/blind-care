from django.shortcuts import render
from user.models import User
from django.core.files.storage import FileSystemStorage
from login.models import Login

# Create your views here.
def user(request):
    if request.method=="POST":
        obj=User()
        obj.user_name=request.POST.get('uname')
        obj.d_o_b=request.POST.get('d.o.b')
        obj.address=request.POST.get('address')
        obj.district=request.POST.get('dist')
        obj.region=request.POST.get('region')
        obj.state=request.POST.get('state')
        obj.gender=request.POST.get('gender')
        obj.email=request.POST.get('email')
        obj.phone_number=request.POST.get('no')
        myfile = request.FILES['image']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name,myfile)
        obj.image = myfile.name
        obj.password=request.POST.get('psw')
        obj.save()

        ob=Login()
        ob.password=obj.password
        ob.user_name=obj.email
        ob.type="user"
        ob.u_id=obj.user_id
        ob.save()

    return render(request,'user/user_register.html')
