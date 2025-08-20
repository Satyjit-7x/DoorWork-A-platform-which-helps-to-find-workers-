from django.contrib import admin
from .models import Customer, Worker,Booking,Feedback  

# Register the models
admin.site.register(Customer)
admin.site.register(Worker)
admin.site.register(Booking)
admin.site.register(Feedback)

