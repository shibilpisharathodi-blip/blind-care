from django.shortcuts import render
from alert.models import Alert

# Create your views here.
def view_alert(request):
    ss=request.session['u_id']
    obj=Alert.objects.filter(blind__user_id=ss)
    context={
        'a':obj
    }
    return render(request,'alert/view_alert.html',context)