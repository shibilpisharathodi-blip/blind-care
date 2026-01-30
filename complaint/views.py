from django.shortcuts import render
from complaint.models import Compliant
import datetime

# Create your views here.
def complaint(request):
    ss = request.session['u_id']
    if request.method == "POST":
        obj=Compliant()
        obj.complaint=request.POST.get('complaint')
        obj.date=datetime.datetime.today()
        obj.time=datetime.datetime.now()
        obj.reply="pending"
        obj.user_id=ss
        obj.save()
    return render(request,'complaint/complaint.html')

def reply(request,idd):
    obj=Compliant.objects.get(compliant_id=idd)
    if request.method=="POST":
        obj.reply=request.POST.get('Reply')
        obj.save()
        return view_comp(request)
    return render(request,'complaint/reply.html')


def view_comp(request):
    obj = Compliant.objects.all()
    context = {
        'a': obj
    }
    return render(request,'complaint/view_complaint_and_post_reply.html',context)

def view_reply(request):
    ss=request.session['u_id']
    obj =Compliant.objects.filter(user_id=ss)
    context = {
        'a': obj
    }

    return render(request,'complaint/view_reply.html',context)