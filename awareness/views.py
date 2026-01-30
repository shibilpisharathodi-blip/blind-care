from django.shortcuts import render
from awareness.models import Awareness

# Create your views here.
def awareness(request):
    ss=request.session['u_id']
    if request.method=="POST":
        obj=Awareness()
        obj.awareness=request.POST.get('Awareness')
        obj.policestation_id=ss
        obj.save()
    return render(request,'awareness/awarness.html')

def view(request):
    obj=Awareness.objects.all()
    context={
        'a':obj
    }
    return render(request,'awareness/view_awareness.html',context)