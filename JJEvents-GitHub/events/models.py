from django.db import models

# Create your models here.
class Event(models.Model):
     category=models.CharField(max_length=50,default="")
     def __str__(self) :
        return self.category
     
class EventDetails(models.Model):
    id=models.AutoField(primary_key= True)
    event_name=models.CharField(max_length=50)
    category=models.ForeignKey(Event,on_delete=models.CASCADE)
    price=models.IntegerField(default=0)
    desc=models.CharField(max_length=300)
    
    image=models.ImageField(upload_to="listing/images",default="")


    def __str__(self) :
        return self.event_name 
    
class Slider(models.Model):
    id = models.AutoField(primary_key= True)
    title = models.CharField(max_length=50)
   
    image=models.ImageField(upload_to="events/images",default="")

 
    def __str__(self) :
        return self.title
    

class Booking(models.Model):
    id=models.AutoField(primary_key=True)
    full_name=models.CharField(max_length=70)
    email=models.CharField(max_length=70,default="")
    phone=models.CharField(max_length=70,default="")
    event_name=models.ForeignKey(EventDetails,on_delete=models.CASCADE)
    message=models.CharField(max_length=300,default="")

    def __str__(self) :
        return self.full_name + " booked " + self.event_name.event_name
    

class Contact(models.Model):
    msg_id=models.AutoField(primary_key=True)
    name=models.CharField(max_length=70)
    email=models.CharField(max_length=70,default="")
    phone=models.CharField(max_length=70,default="")
    message=models.CharField(max_length=300,default="")

    def __str__(self) :
        return self.name