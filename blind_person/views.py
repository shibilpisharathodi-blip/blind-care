from django.shortcuts import render
from blind_person.models import Blind
from django.core.files.storage import FileSystemStorage
# Create your views here.
def blind_person(request):
    ss=request.session['u_id']
    if request.method=="POST":
        obj=Blind()
        obj.name=request.POST.get('Name')
        obj.age=request.POST.get('age')
        obj.gender=request.POST.get('Gender')
        obj.address=request.POST.get('address')
        obj.email=request.POST.get('e-mail')
        obj.phone_number=request.POST.get('phonenumber')
        myfile=request.FILES['image']
        fs=FileSystemStorage()
        filename=fs.save(myfile.name,myfile)
        obj.image=myfile.name
        obj.user_id=ss
        obj.latitude='pending'
        obj.longitude='pending'
        obj.blind_no=request.POST.get('cno')
        obj.save()
    return render(request,'blind_person/blind_register.html')

def view(request):
    obj=Blind.objects.all()
    context={
        'a':obj
    }
    return render(request,'blind_person/view.html',context)





