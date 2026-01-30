from django.shortcuts import render
from instructions.models import Instruction
# Create your views here.
def instructions(request):
    ss = request.session['u_id']
    if request.method=="POST":
        obj=Instruction()
        obj.instruction=request.POST.get('instruction')
        obj.policestation_id=ss
        obj.save()

    return render(request,'instructions/instruction.html')
def view(request):
    obj = Instruction.objects.all()
    context = {
        'a': obj
    }

    return render(request,'instructions/view_instructions.html',context)
