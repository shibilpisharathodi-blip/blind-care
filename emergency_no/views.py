from django.shortcuts import render
from emergency_no.models import EmergencyNo
# Create your views here.
def emergency_no(request):
    ss = request.session['u_id']
    if request.method=="POST":
        obj=EmergencyNo()
        obj.emergency_no=request.POST.get('emergency_no')
        obj.policestation_id=ss
        obj.save()

    return render(request,'emergency_no/emergency_no.html')
def view(request):
    obj = EmergencyNo.objects.all()
    context = {
        'a': obj
    }
    return render(request,'emergency_no/view_emergencyno.html',context)
