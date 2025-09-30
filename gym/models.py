from django.db import models
from django.core.validators import FileExtensionValidator
from django.core.validators import MinValueValidator
from django.core.validators import MaxValueValidator
class guest(models.Model):
    name=models.CharField(max_length=150)
    email=models.CharField(max_length=150)
    phone=models.CharField(max_length=150)
    address=models.CharField(max_length=150)
    dob=models.CharField(max_length=150)
    password=models.CharField(max_length=150)
    
    
class member(models.Model):
    name=models.CharField(max_length=150)
    email=models.CharField(max_length=150)
    phone=models.CharField(max_length=150)
    address=models.CharField(max_length=150)
    dob=models.CharField(max_length=150)
    password=models.CharField(max_length=150)
    age=models.CharField(max_length=150)
    status=models.CharField(max_length=150)
    gid=models.CharField(max_length=150)
    lastgpay=models.DateField(null=True)
    validdate=models.DateField(null=True)
    category=models.CharField(max_length=150)
    
class memberreward(models.Model):
    mid=models.CharField(max_length=150)
    rate=models.CharField(max_length=150)
    desc=models.CharField(max_length=150)
    date=models.CharField(max_length=150)
    tid=models.CharField(max_length=150)
   
    
class trainer(models.Model):
    name=models.CharField(max_length=150)
    email=models.CharField(max_length=150)
    phone=models.CharField(max_length=150)
    address=models.CharField(max_length=150)
    dob=models.CharField(max_length=150)
    password=models.CharField(max_length=150)
    age=models.CharField(max_length=150)
    experience=models.CharField(max_length=150)
    salary=models.CharField(max_length=150)
    specialisation=models.CharField(max_length=150)
class product(models.Model):
    name=models.CharField(max_length=150)
    quantity=models.CharField(max_length=150)
    amount=models.CharField(max_length=150)
    image=models.FileField(max_length=150)
class blog(models.Model):
    name=models.CharField(max_length=150)
    image=models.FileField(max_length=150)
    description=models.CharField(max_length=150)
    
    
class charts(models.Model):
    day=models.CharField(max_length=150)
    time=models.CharField(max_length=150)
    trainclass=models.CharField(max_length=150)
    tid=models.CharField(max_length=150)
    category=models.CharField(max_length=150)

class vedio(models.Model):
    name=models.CharField(max_length=150)
    file=models.FileField(max_length=150)
    description=models.CharField(max_length=150)
    
class tvedio(models.Model):
    tid=models.CharField(max_length=150)
    name=models.CharField(max_length=150)
    file=models.FileField(max_length=150)
    description=models.CharField(max_length=150)
    
    
    
class Plan(models.Model):
    plan_choice =models.CharField(max_length=150) 
    title = models.CharField(max_length=150) 
    details = models.CharField(max_length=150) 
    price = models.IntegerField(help_text="Price Must Be Less than 99999",validators=[MaxValueValidator(99999),MinValueValidator(0)])
    duration =models.CharField(max_length=150) 
        
        
class shedule(models.Model):
    tid =models.CharField(max_length=150) 
    mid = models.CharField(max_length=150) 
    time = models.CharField(max_length=150) 
    day = models.CharField(max_length=150) 
    descrption = models.CharField(max_length=150)
    category = models.CharField(max_length=150)    
        
class payment(models.Model):
    uid=models.CharField(max_length=150)
    pid=models.CharField(max_length=150)
    amount=models.CharField(max_length=150)
    quantity=models.CharField(max_length=150)
    date=models.DateField(auto_now_add=True)
    cardname=models.CharField(max_length=150)
    cardnumber=models.CharField(max_length=150)
    cardyear=models.CharField(max_length=150)
    cardmonth=models.CharField(max_length=150)
    cardtype=models.CharField(max_length=150)
    cvv=models.CharField(max_length=150)
    ptype=models.CharField(max_length=150)
    
    
class feedback(models.Model):
    mid=models.CharField(max_length=150)
    feedback=models.CharField(max_length=150)
    email=models.CharField(max_length=150)
        
class student_attendance(models.Model):
    st_id=models.CharField(max_length=150)
    date=models.CharField(max_length=150)
    status=models.CharField(max_length=150)
    