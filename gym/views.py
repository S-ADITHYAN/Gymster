from django.http import HttpResponse,HttpResponseRedirect
from django.shortcuts import render
from django.shortcuts import redirect
from django.urls import reverse
from  django.core.files.storage import FileSystemStorage
from ml_code.create_db import create_data
from ml_code.train_db import train_faces
from ml_code.face_recognition import face_recognize
import cv2
import os
import numpy as np
import datetime
from .models import *


def markattendence(request):
    face_recognize("entry")
    return redirect(index) 

def viewattendence(request):
    a=request.session['mid']
    sel2=member.objects.get(id=request.session['mid'])
    d=datetime.date.today()
    sel=student_attendance.objects.filter(st_id=a)
    sel1=member.objects.all()
    for i in sel:
        for j in sel1:
            if str(i.st_id)==str(j.id):
                i.st_id=j.name

    return render(request,'viewattendence.html',{'result':sel,'result1':sel2,'res':d})

def index(request):
    return render(request,'index.html')
def home(request):
    msg="null"
    return render(request,'index.html',{'res1':msg})
def dash(request):
    return render(request,'admin/index.html')
    
def workoutshedule(request):
    sel=member.objects.filter(status='approved')
    id=request.session['tid']
    category1="weight gain"
    category2="weight loss"
    category3="body building"
    sel1=shedule.objects.filter(tid=id,category=category1)
    sel2=shedule.objects.filter(tid=id,category=category2)
    sel3=shedule.objects.filter(tid=id,category=category3)
    return render(request,'trainer/workoutshedule.html',{'res1':sel1,'result':sel,'res2':sel2,'res3':sel3})
    

def uploadvedio(request):
    sel=tvedio.objects.all()

    return render(request,'trainer/vedio.html',{'result':sel})
    
def reward(request):
    sel=member.objects.all()
    sel1=memberreward.objects.all()
    sel2=trainer.objects.all()
    
    return render(request,'trainer/reward.html',{'res1':sel1,'res':sel})  
def viewallattendence(request):
    sel=student_attendance.objects.all()
    ins=member.objects.all()
    for i in sel:
        for j in ins:
            if str(i.st_id)==str(j.id):
                i.st_id=j.name
    return render(request,'admin/attendance.html',{'res':sel})
    
    
def adminviewfeedback(request):
    sel=feedback.objects.all()
    ins=member.objects.all()
    for i in sel:
        for j in ins:
            if str(i.mid)==str(j.id):
                i.mid=j.name
    return render(request,'admin/viewfeedback.html',{'res':sel})
    
def viewallattendence1(request):
    sel=student_attendance.objects.all()
    ins=member.objects.all()
    for i in sel:
        for j in ins:
            if str(i.st_id)==str(j.id):
                i.st_id=j.name
    return render(request,'trainer/attendance1.html',{'res':sel})
    
def viwpay(request):
    sel=payment.objects.all()
    ins=member.objects.all()
    for i in sel:
        for j in ins:
            if str(i.uid)==str(j.id):
                i.uid=j.name
    sel1=payment.objects.filter(ptype="gpay")
    ins=member.objects.all()
    for i in sel1:
        for j in ins:
            if str(i.uid)==str(j.id):
                i.uid=j.name
    sel2=payment.objects.filter(ptype="ppay")
    ins=member.objects.all()
    for i in sel2:
        for j in ins:
            if str(i.uid)==str(j.id):
                i.uid=j.name
    return render(request,'admin/viewpay.html',{'res':sel,'res1':sel1,'res2':sel2})
    
def reports(request):
    sel=payment.objects.all()
    ins=member.objects.all()
    for i in sel:
        for j in ins:
            if str(i.uid)==str(j.id):
                i.uid=j.name
    return render(request,'admin/reports.html',{'res':sel})
    
    
def search(request):
    if request.method=="POST":
        fromdate=request.POST.get('fromdate')
        todate=request.POST.get('todate')
        sel=payment.objects.filter(date__range=(fromdate,todate))
        print(sel)
        ins=member.objects.all()
        for i in sel:
            for j in ins:
                if str(i.uid)==str(j.id):
                    i.uid=j.name
        return render(request,'admin/reports.html',{'res':sel})
    
     
def viewdiett(request):
    sel=shedule.objects.all()
    sel1=member.objects.all()
    sel2=trainer.objects.all()
    for i in sel:
        for j in sel1:
            if str(i.mid)==str(j.id):
                i.mid=j.name
        for k in sel2:
            if str(i.tid)==str(k.id):
                i.tid=k.name
    return render(request,'viewdiett.html',{'res':sel})
    
    
def addday(request,id):
    sel=charts.objects.filter(day=id)
    ins=trainer.objects.all()
    for i in sel:
        for j in ins:
            if str(i.tid)==str(j.id):
                i.tid=j.name

    return render(request,'viewdietchart1.html',{'res':sel})
        
def viewdietchart(request):
    sel1=member.objects.get(id=request.session['mid'])
    d=datetime.date.today()
    m=member.objects.get(id=request.session['mid'])
    m1=trainer.objects.get(specialisation="body builder")
    m2=trainer.objects.get(specialisation="fitness trainer")
    
    cat=m.category
    t1=m1.name
    t2=m2.name
    
    sel2=charts.objects.filter(tid="2",category=cat,time="breakfast")
    sel3=charts.objects.filter(tid="2",category=cat,time='lunch')
    sel4=charts.objects.filter(tid="2",category=cat,time='snacks')
    sel5=charts.objects.filter(tid="2",category=cat,time='dinner')
    sel6=charts.objects.filter(tid="1",category=cat,time="breakfast")
    sel7=charts.objects.filter(tid="1",category=cat,time='lunch')
    sel8=charts.objects.filter(tid="1",category=cat,time='snacks')
    sel9=charts.objects.filter(tid="1",category=cat,time='dinner')
    return render(request,'viewdietchart.html',{'result1':sel1,'result':d,'res2':sel2,'res3':sel3,'res4':sel4,'res5':sel5,'res6':sel6,'res7':sel7,'res8':sel8,'res9':sel9,'res10':t1,'res11':t2})
    
def dashtrainer(request):
    return render(request,'trainer/index.html')
    
    
def login(request):
    return render(request,'login.html')

        

    
def apply(request):
    us=guest.objects.get(id=request.session['oid'])
    return render(request,'apply.html',{'res':us})
def viewapply(request):
    us=member.objects.filter(gid=request.session['oid'])
    return render(request,'viewapply.html',{'res':us})
    
def register(request):
    return render(request,'register.html')
def userregister(request):
    return render(request,'userregister.html')
        
def formmember(request):
    sel=member.objects.filter(status='pending')
    sel1=member.objects.filter(status='approved')
    return render(request,'admin/member.html',{'result1':sel1,'result':sel})
    
def viewmember(request):
    sel=member.objects.all()
    return render(request,'admin/member.html',{'result':sel})
    
def formchart(request):
    sel=charts.objects.filter(id=request.session['tid'])
    sel1=charts.objects.filter(tid=request.session['tid'],category="weight loss",time="breakfast")
    sel2=charts.objects.filter(tid=request.session['tid'],category='weight loss',time='lunch')
    sel3=charts.objects.filter(tid=request.session['tid'],category='weight loss',time='snacks')
    sel4=charts.objects.filter(tid=request.session['tid'],category='weight loss',time='dinner')
    sel5=charts.objects.filter(tid=request.session['tid'],category="weight gain",time="breakfast")
    sel6=charts.objects.filter(tid=request.session['tid'],category='weight gain',time='lunch')
    sel7=charts.objects.filter(tid=request.session['tid'],category='weight gain',time='snacks')
    sel8=charts.objects.filter(tid=request.session['tid'],category='weight gain',time='dinner')
    sel9=charts.objects.filter(tid=request.session['tid'],category="body building",time="breakfast")
    sel10=charts.objects.filter(tid=request.session['tid'],category='body building',time='lunch')
    sel11=charts.objects.filter(tid=request.session['tid'],category='body buildng',time='snacks')
    sel12=charts.objects.filter(tid=request.session['tid'],category='body building',time='dinner')
    
    return render(request,'trainer/chart.html',{'result':sel,'res':sel1,'res1':sel2,'res2':sel3,'res3':sel4,'res4':sel5,'res5':sel6,'res6':sel7,'res7':sel8,'res8':sel9,'res9':sel10,'res10':sel11,'res11':sel12})
           
        
 
           
def approvemember(request,id):
    sel=member.objects.get(id=id)
    name=sel.name
    email=sel.email
    phone=sel.phone
    address=sel.address
    dob=sel.dob
    password=sel.password
    age=sel.age
    donor=member(name=name,email=email,phone=phone,address=address,age=age,dob=dob,password=password,status='approved',id=id)
    donor.save()
    return redirect(formmember)
                 
def rejectmember(request,id):
    sel=member.objects.get(id=id)
    name=sel.name
    email=sel.email
    phone=sel.phone
    address=sel.address
    dob=sel.dob
    password=sel.password
    age=sel.age
    donor=member(name=name,email=email,phone=phone,address=address,age=age,dob=dob,password=password,status='reject',id=id)
    donor.save()
    return redirect(formmember)
            
def formtrainer(request):
    sel=trainer.objects.all()
    return render(request,'admin/trainer.html',{'result':sel})
                
def dasht(request):
    return render(request,'trainer/index.html')
                
def formproduct(request):
    sel=product.objects.all()
    return render(request,'admin/product.html',{'result':sel})

def formvedio(request):
    sel=vedio.objects.all()

    return render(request,'admin/vedio.html',{'result':sel})
def formvedio(request):
    sel=vedio.objects.all()

    return render(request,'admin/vedio.html',{'result':sel})
                
        
        
def viewmproduct(request):
    sel=product.objects.all()
    sel1=member.objects.get(id=request.session['mid'])
    d=datetime.date.today()

    return render(request,'viewproducts.html',{'result':sel,'result1':sel1,'res':d})
           
def feedbackk(request):
    return render(request,'feedback.html')
                 
                 
def vusers(request):
    sel=trainer.objects.all()

    return render(request,'vusers.html',{'result':sel})
    
def paymet(request):
    sel=member.objects.get(id=request.session['mid'])
    sel1=Plan.objects.all() 
    return render(request,'paymet.html',{'result':sel,'result1':sel1})
    
def payplan(request,id):
    sel=Plan.objects.filter(id=id)
    sel1=member.objects.get(id=request.session['mid'])
    return render(request,'gpayy.html',{'result':sel,'result1':sel1})  
    
def payymet(request):
    if request.method=="POST":
        name=request.POST.get('platitle')
        amount=int(request.POST.get('amount'))
        cardname=request.POST.get('cardname')
        cardnumber=request.POST.get('cardnumber')
        cardtype=request.POST.get('cardtype')
        cardyear=request.POST.get('cardyear')
        cardmonth=request.POST.get('cardmonth')
        cvv=request.POST.get('cvv')
        quantity=1
        total=amount*quantity
        a=request.session['mid']
        donor=payment(pid=name,uid=a,cardname=cardname,cardnumber=cardnumber,amount=amount,cardtype=cardtype,cardyear=cardyear,cardmonth=cardmonth,cvv=cvv,quantity=quantity,ptype="gpay")
        donor.save()
        d=datetime.datetime.now()
        member.objects.filter(id=request.session['mid']).update(lastgpay=d)
        sel=member.objects.get(id=request.session['mid'])
        if sel.validdate == "":
            d+=datetime.timedelta(days=30)
            member.objects.filter(id=request.session['mid']).update(validdate=d)
        else:
            va=sel.validdate
            va+=datetime.timedelta(days=30)
            member.objects.filter(id=request.session['mid']).update(validdate=va)
        return redirect(paymet)

def upproduct(request,id):
    sel=product.objects.get(id=id)
    return render(request,'admin/updateproduct.html',{'result':sel})
    
def updproduct(request,id):
    if request.method=="POST":
        name=request.POST.get('name')
        amount=request.POST.get('amount')
        quantity=request.POST.get('quantity')
        myfile=request.FILES['img']
        fs= FileSystemStorage()
        filename=fs.save(myfile.name,myfile)
        product.objects.filter(id=id).update(name=name,amount=amount,quantity=quantity,image=myfile)
        return redirect(formproduct)  
def dash2(request):
    return redirect(dash) 
def logout2(request):
    return redirect(logout)  
def upgymfee(request):
    sel=Plan.objects.filter(id=1)
    return render(request,'admin/updategymfee.html',{'result':sel})
def updgymfee(request,id):
    if request.method=="POST":
        price=request.POST.get('amount')
        Plan.objects.filter(id=id).update(price=price)
        return redirect(upgymfee)

def adfeedback(request):
    if request.method=="POST":
        feedback1=request.POST.get('message')
        mid=request.session['mid']
        s1=member.objects.get(id=request.session['mid'])
        email=s1.email
        donor=feedback(feedback=feedback1,mid=mid,email=email)
        donor.save()
        return redirect(home) 

def rward(request):
    sel=member.objects.all()
    
    sel2=trainer.objects.all()
    m=member.objects.get(id=request.session['mid'])
    mem=m.name
    sel1=memberreward.objects.filter(mid=mem)        
        
    return render(request,'rewards.html',{'res1':sel1,'res':sel})    
def deletediet(request,cat):
    sel1=charts.objects.filter(tid=request.session['tid'],category=cat)
    sel1.delete()
    return redirect(formchart)

def tviewusers(request):
    sel=member.objects.filter(status='approved')
    return render(request,'trainer/category.html',{'result':sel})    

def book(request,id):
    sel=product.objects.get(id=id)

    return render(request,'pay.html',{'result':sel})
       
def viewworkouts(request):
    sel=shedule.objects.all()
    sel1=member.objects.get(id=request.session['mid'])
    d=datetime.date.today()
    id=request.session['mid']
    m=member.objects.filter(id=request.session['mid'])
    category1=m[0].category
    sel3=shedule.objects.filter(category=category1)
    return render(request,'viewworkouts.html',{'result':sel,'result1':sel1,'res':d,'res1':sel3})
                 
def viewvedios(request):
    sel=vedio.objects.all()
    sel2=tvedio.objects.all()
    sel3=blog.objects.all()
    sel4=trainer.objects.all()
    sel1=member.objects.get(id=request.session['mid'])
    d=datetime.date.today()
    return render(request,'viewvedio.html',{'result':sel,'result1':sel1,'res':d,'result2':sel2,'result3':sel3,'result4':sel4})
                
                
def mprofile(request):
    sel=member.objects.get(id=request.session['mid'])
    d=datetime.date.today()
    return render(request,'profile.html',{'result':sel,'res':d})
         
def editprofile(request,id):
    sel=member.objects.get(id=id)

    return render(request,'editprofile.html',{'result':sel})
                           
def formblog(request):
    sel=blog.objects.all()

    return render(request,'admin/blog.html',{'result':sel})
def delblog(request,id):
    sel=blog.objects.get(id=id)
    sel.delete()
    return redirect(formblog)
def delproduct(request,id):
    sel=product.objects.get(id=id)
    sel.delete()
    return redirect(formproduct)
    
def delvedio(request,id):
    sel=vedio.objects.get(id=id)
    sel.delete()
    return redirect(formvedio)
    
def delvideo(request,id):
    sel=tvedio.objects.get(id=id)
    sel.delete()
    return redirect(uploadvedio)      
def addlogin(request):
    email = request.POST.get('email')
    password = request.POST.get('password')
    if email == 'admin@gmail.com' and password =='admin':
        request.session['logintdetail'] = email
        request.session['admin'] = 'admin'
        return render(request,'admin/index.html')

    elif trainer.objects.filter(email=email,password=password).exists():
        userdetails=trainer.objects.get(email=request.POST['email'], password=password)
        if userdetails.password == request.POST['password']:
            request.session['tid'] = userdetails.id
            request.session['tname'] = userdetails.name

            request.session['temail'] = email

            request.session['user'] = 'trainer'

            
            return render(request,'trainer/index.html')


    elif member.objects.filter(email=email,password=password,status='approved').exists():
        userdetails=member.objects.get(email=request.POST['email'], password=password,status='approved')
        if userdetails.password == request.POST['password']:
            request.session['mid'] = userdetails.id
            request.session['mname'] = userdetails.name

            request.session['memail'] = email

            request.session['vol'] = 'member'
            ins2=trainer.objects.all()
            sel=charts.objects.all()
            ins=trainer.objects.all()
            for i in sel:
                for j in ins:
                    if str(i.tid)==str(j.id):
                        i.tid=j.name
            ins1=member.objects.filter(id=request.session['mid']) 
            d=datetime.date.today()
            td=ins1[0].validdate
            
            bd5=td - datetime.timedelta(days=5)
            bd4=td - datetime.timedelta(days=4)
            bd3=td - datetime.timedelta(days=3)
            bd2=td - datetime.timedelta(days=2)
            bd1=td - datetime.timedelta(days=1)
            if bd5 == d:
                msg="pay ur gym fee"       
            elif bd4 == d:
                msg="pay ur gym fee"
            elif bd3 == d:
                msg="pay ur gym fee"
            elif bd2 == d:
                msg="pay ur gym fee"
            elif bd1 == d:
                msg="pay ur gym fee"
            else:
                msg="null"
        return render(request,'index.html',{'res':ins1,'res1':msg,'res2':ins2,'res3':sel})

    elif guest.objects.filter(email=email,password=password).exists():
        orgdetails = guest.objects.get(
            email=request.POST['email'], password=password)
        if orgdetails.password == request.POST['password']:
            request.session['oid'] = orgdetails.id
            request.session['oname'] = orgdetails.name

            request.session['oemail'] = email

            request.session['org'] = 'guest'

            return render(request, 'index.html')

    else:
        return render(request, 'login.html', {'status': 'Invalid Email or Password'})



def logout(request):
    session_keys = list(request.session.keys())
    for key in session_keys:
        del request.session[key]
    return redirect(index) 

def addpayy(request):
    if request.method=="POST":
        name=request.POST.get('pid')
        amount=int(request.POST.get('amount'))
        cardname=request.POST.get('cardname')
        cardnumber=request.POST.get('cardnumber')
        cardtype=request.POST.get('cardtype')
        cardyear=request.POST.get('cardyear')
        cardmonth=request.POST.get('cardmonth')
        cvv=request.POST.get('cvv')
        quantity=int(request.POST.get('quantity'))
        
        total=amount*quantity
        a=request.session['mid']
        sel=product.objects.get(name=name)
        b=sel.name
        c=int(sel.quantity)
        d=sel.amount
        f=sel.image
        idd=sel.id
        balance=c-quantity
        ins=product(name=b,amount=d,image=f,quantity=balance,id=idd)
        ins.save()
        
        donor=payment(pid=name,uid=a,cardname=cardname,cardnumber=cardnumber,amount=total,cardtype=cardtype,cardyear=cardyear,cardmonth=cardmonth,cvv=cvv,quantity=quantity,ptype="ppay")
        donor.save()
        return redirect(viewmproduct)
       

def addtrainer(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        address=request.POST.get('address')
        dob=request.POST.get('dob')
        age=request.POST.get('age')
        salary=request.POST.get('salary')
        password=request.POST.get('password')
        experience=request.POST.get('experience')

        donor=trainer(name=name,email=email,phone=phone,address=address,salary=salary,age=age,dob=dob,experience=experience,password=password)
        donor.save()
        return render(request,'admin/trainer.html',{'status':'Successfully Added'})
def addedittrainer(request,id):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        address=request.POST.get('address')
        dob=request.POST.get('dob')
        age=request.POST.get('age')
        salary=request.POST.get('salary')
        password=request.POST.get('password')
        experience=request.POST.get('experience')

        donor=trainer(name=name,email=email,phone=phone,address=address,salary=salary,age=age,dob=dob,experience=experience,password=password,id=id)
        donor.save()
        return redirect(trainerprofile)
def addreward(request):
    if request.method=="POST":
        mid=request.POST.get('mid')
        rate=request.POST.get('rate')
        desc=request.POST.get('desc')
        date=request.POST.get('date')
        tid=request.session['tid']
        mem=member.objects.get(id=mid)
        tr=trainer.objects.get(id=tid)
        memb=mem.name
        trai=tr.name
       
        donor=memberreward(mid=memb,rate=rate,desc=desc,date=date,tid=trai)
        donor.save()
        return redirect(reward)
def addchart(request):
    if request.method=="POST":
        day=request.POST.get('day')
        time1=request.POST.get('time1')
        desc1=request.POST.get('desc1')
        time2=request.POST.get('time2')
        desc2=request.POST.get('desc2')
        time3=request.POST.get('time3')
        desc3=request.POST.get('desc3')
        time4=request.POST.get('time4')
        desc4=request.POST.get('desc4')
        cat=request.POST.get('category')
        uid=request.session['tid'] 
        donor=charts(day=day,time=time1,trainclass=desc1,tid=uid,category=cat)
        donor.save()
        donor=charts(day=day,time=time2,trainclass=desc2,tid=uid,category=cat)
        donor.save()
        donor=charts(day=day,time=time3,trainclass=desc3,tid=uid,category=cat)
        donor.save()
        donor=charts(day=day,time=time4,trainclass=desc4,tid=uid,category=cat)
        donor.save()
        
        return redirect(formchart)
       
def addfeedback(request):
    if request.method=="POST":
        feedback1=request.POST.get('feedback')
        mid=request.session['mid']
        s1=member.objects.get(id=request.session['mid'])
        email=s1.email
        donor=feedback(feedback=feedback1,mid=mid,email=email)
        donor.save()
        return render(request,'feedback.html',{'status':'Successfully Added'})
        
        
   
def addusers(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        address=request.POST.get('address')
        dob=request.POST.get('dob')
        age=request.POST.get('age')
        password=request.POST.get('password')
        category=request.POST.get('category')
        donor=member(name=name,email=email,phone=phone,address=address,age=age,dob=dob,password=password,category=category,status='pending')
        donor.save()
        student_id=member.objects.get(email=email)
        create_data(str(student_id.id))
        train_faces()
        return render(request,'userregister.html',{'status':'Successfully Added'})
def adduser(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        address=request.POST.get('address')
        dob=request.POST.get('dob')
        age=request.POST.get('age')
        password=request.POST.get('password')
        category=request.POST.get('category')
        gid=request.POST.get('gid')
        d=datetime.datetime.now()
        v=d+datetime.timedelta(days=30)
        donor=member(name=name,gid=gid,email=email,phone=phone,address=address,age=age,dob=dob,password=password,category=category,lastgpay=d,validdate=v,status='pending')
        donor.save()
        student_id=member.objects.get(email=email)
        create_data(str(student_id.id))
        train_faces()
        return render(request,'apply.html',{'status':'Successfully Added'})         
def addediitprofile(request,id):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        address=request.POST.get('address')
        dob=request.POST.get('dob')
        age=request.POST.get('age')
        password=request.POST.get('password')

        donor=member(name=name,email=email,phone=phone,address=address,age=age,dob=dob,password=password,status='approved',id=id)
        donor.save()
        
        return redirect(mprofile)
def addguest(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        address=request.POST.get('address')
        dob=request.POST.get('dob')
        password=request.POST.get('password')

        donor=guest(name=name,email=email,phone=phone,address=address,dob=dob,password=password)
        donor.save()
        return render(request,'userregister.html',{'status':'Successfully Added'})

def addshedule(request):
    if request.method=="POST":
        id=request.session['tid']
        category=request.POST.get('category')
        mid=request.POST.get('mid')
        time=request.POST.get('time')
        day1=request.POST.get('day1')
        descrption1=request.POST.get('descrption1')
        day2=request.POST.get('day2')
        descrption2=request.POST.get('descrption2')
        day3=request.POST.get('day3')
        descrption3=request.POST.get('descrption3')
        day4=request.POST.get('day4')
        descrption4=request.POST.get('descrption4')
        day5=request.POST.get('day5')
        descrption5=request.POST.get('descrption5')
        day6=request.POST.get('day6')
        descrption6=request.POST.get('descrption6')
        donor1=shedule(category=category,mid=mid,time=time,day=day1,tid=id,descrption=descrption1)
        donor1.save()
        donor2=shedule(category=category,mid=mid,time=time,day=day2,tid=id,descrption=descrption2)
        donor2.save()
        donor3=shedule(category=category,mid=mid,time=time,day=day3,tid=id,descrption=descrption3)
        donor3.save()
        donor4=shedule(category=category,mid=mid,time=time,day=day4,tid=id,descrption=descrption4)
        donor4.save()
        donor5=shedule(category=category,mid=mid,time=time,day=day5,tid=id,descrption=descrption5)
        donor5.save()
        donor6=shedule(category=category,mid=mid,time=time,day=day6,tid=id,descrption=descrption6)
        donor6.save()
        return redirect(workoutshedule)


def addproduct(request):
    sel=product.objects.all()

    if request.method=="POST":
        name=request.POST.get('name')
        amount=request.POST.get('amount')
        quantity=request.POST.get('quantity')
        myfile=request.FILES['img']
        fs= FileSystemStorage()
        filename=fs.save(myfile.name,myfile)
        org=product(name=name,amount=amount,quantity=quantity,image=myfile)
        org.save()
        return render(request,'admin/product.html',{'result':sel})
        
def addblog(request):
    sel=blog.objects.all()

    if request.method=="POST":
        name=request.POST.get('name')
        desc=request.POST.get('desc')
        myfile=request.FILES['img']
        fs= FileSystemStorage()
        filename=fs.save(myfile.name,myfile)
        org=blog(name=name,description=desc,image=myfile)
        org.save()
        return redirect(formblog)
                
def addvedio(request):
    sel=vedio.objects.all()

    if request.method=="POST":
        name=request.POST.get('name')
        desc=request.POST.get('desc')
        myfile=request.FILES['img']
        fs= FileSystemStorage()
        filename=fs.save(myfile.name,myfile)
        org=vedio(name=name,description=desc,file=myfile)
        org.save()
        return redirect(formvedio)
        
def addupvedio(request):
    sel=vedio.objects.all()

    if request.method=="POST":
        tid=request.session['tid']
        name=request.POST.get('name')
        desc=request.POST.get('desc')
        myfile=request.FILES['img']
        fs= FileSystemStorage()
        filename=fs.save(myfile.name,myfile)
        org=tvedio(name=name,tid=tid,description=desc,file=myfile)
        org.save()
        return redirect(uploadvedio)
        
        
        
def trainerprofile(request):
    id=request.session['tid'] 
    sel=trainer.objects.get(id=id)
    return render(request,'trainer/profile.html',{'result':sel})
            
def edittrainer(request,id):
    sel=trainer.objects.get(id=id)
    return render(request,'trainer/editprofile.html',{'result':sel})
    