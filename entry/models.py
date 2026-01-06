from django.db import models
from phone_field import PhoneField

# Create your models here.
class Entry(models.Model):
    name= models.CharField(max_length=100)
    section= models.CharField(max_length=100)
    email= models.EmailField()
    #phone =  PhoneField(blank=True, help_text="Contact phone number")
    mobile= models.CharField(max_length=15)
    sign= models.ImageField(upload_to='signatures/')
    created = models.DateTimeField(auto_now_add=True)


    def __str__(self):
            return self.name

     
