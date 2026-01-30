from django.shortcuts import render
from criminal_details.models import CriminalDetail
from django.core.files.storage import FileSystemStorage
# Create your views here.
def criminal_details(request):
    ss = request.session['u_id']
    if request.method == "POST":
        obj=CriminalDetail()
        myfile = request.FILES['image']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.image = myfile.name
        obj.name=request.POST.get('name')
        obj.policestation_id=ss
        obj.save()
    return render(request,'criminal_details/criminal_details.html')

def view(request):
    obj =CriminalDetail.objects.all()
    context = {
        'a': obj
    }
    return render(request,'criminal_details/view_criminal.html',context)
