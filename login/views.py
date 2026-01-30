from django.shortcuts import render
from login.models import Login
from django.http import HttpResponseRedirect
# Create your views here.

def login(request):
    if request.method=="POST":
        username=request.POST.get('uname')
        password=request.POST.get('psw')
        obj=Login.objects.filter(user_name=username,password=password)
        tp=""
        for ob in obj:
            tp=ob.type
            uid=ob.u_id
            if tp=="user":
                request.session['u_id']=uid
                return HttpResponseRedirect('/temp/user/')
            elif tp=="police":
                request.session['u_id'] = uid
                return HttpResponseRedirect('/temp/police_station/')
        else:
            objlist="username or password is incorrect...please try again"
            context={
                'msg':objlist
            }
            return render(request,'login/login.html',context)

    return render(request,'login/login.html')

import smtplib

def forget_password(request):
    email = "projectmailbg@gmail.com"
    if request.method=="POST":
        em=request.POST.get('mail')
        if Login.objects.filter(user_name=em).exists():
            ob=Login.objects.get(user_name=em)
            pwd=ob.password
            sub = "Forget Password"
            msg = 'Username:'+em+'& Password: '+pwd
            text = f'subject :{sub}\n\n{msg}'
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(email, 'iqjjrhsyerovorav')
            server.sendmail(email, str(em), text)
        else:
            message="Invalid Username"
            context={
                'msg':message
            }
            return render(request, 'login/forget_pwd.html',context)
    return render(request,'login/forget_pwd.html')