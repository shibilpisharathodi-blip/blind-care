from django.shortcuts import render
from family.models import Family
from django.core.files.storage import FileSystemStorage
# Create your views here.
def family(request):
    ss = request.session['u_id']
    if request.method=="POST":
        obj=Family()
        obj.user_name=request.POST.get('name')
        obj.phone_no=request.POST.get('phone number')
        obj.relation=request.POST.get('relation')
        myfile = request.FILES['image']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name,myfile)
        obj.image = myfile.name
        obj.user_id=ss
        obj.save()
    return render(request,'family/family.html')
