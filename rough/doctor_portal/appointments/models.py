from django.db import models
from django.contrib.auth.models import User 
 
class Appointment(models.Model): 
    STATUS_CHOICES = [ 
        ('PENDING', 'Pending'), 
        ('ACCEPTED', 'Accepted'), 
        ('CANCELLED', 'Cancelled'), 
    ] 
    doctor = models.ForeignKey(User, on_delete=models.CASCADE) 
    patient_name = models.CharField(max_length=100) 
    date = models.DateField() 
    time = models.TimeField() 
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')
# Create your models here.
