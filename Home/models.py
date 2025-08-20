from django.db import models
from django.contrib.auth.models import User



class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
    phone_number = models.CharField(max_length=10, unique=True) 
    address = models.CharField(max_length=255)  
    city = models.CharField(max_length=100)


class Worker(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)  
    phone_number = models.CharField(max_length=15, unique=True) 
    city = models.CharField(max_length=100)
    field = models.CharField(max_length=100) 
    experience = models.IntegerField()
    rating = models.FloatField(default=0.0)
    fees = models.DecimalField(max_digits=10, decimal_places=2,default=500)
    service_count = models.PositiveIntegerField(default=0)


class Booking(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    worker = models.ForeignKey(Worker, on_delete=models.CASCADE)
    payment_status = models.CharField(max_length=20, choices=[('Pending', 'Pending'), ('Completed', 'Completed')] ,default='Pending')
    rating = models.FloatField(default=0.0)
    request_status = models.CharField(
        max_length=10,
        choices=[("Pending", "Pending"), ("Accepted", "Accepted"), ("Rejected", "Rejected")],default="Pending")

class Feedback(models.Model):
    name = models.CharField(max_length=100, default='Anonymous')
    feedback = models.TextField()
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    created_at = models.DateTimeField(auto_now_add=True)
    is_for_worker = models.BooleanField(default=False)  # True if feedback is for workers, False if for customers

