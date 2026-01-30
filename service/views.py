from django.shortcuts import render
from service.models import Service
# Create your views here.
def service(request):
    ss = request.session['u_id']
    if request.method=="POST":
        obj=Service()
        obj.service=request.POST.get('Service')
        obj.policestation_id=ss
        obj.save()

    return render(request,'service/service.html')
def view(request):
    obj = Service.objects.all()
    context = {
        'a': obj
    }
    return render(request,'service/view_service.html',context)
