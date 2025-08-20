from django.shortcuts import render, HttpResponse,redirect
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.http import JsonResponse
from .models import Customer,Worker,Booking,Feedback
from django.contrib import messages
from django.contrib.auth import login as auth_login, authenticate , logout



def home(request):
    return render(request,'Home.html')

def register(request):
    return render(request,'Register.html')

def login(request):
    return render(request,'Login.html')

def reg_worker(request):
    return render(request,'Register_worker.html')

def category(request):
    return render(request,'Category.html')

def cnt(request):
    return render(request,'cnt.html')

def feedback(request):
    if request.method == 'POST':

        name = request.POST.get('name')
        feedback_text = request.POST.get('feedback')
        rating = request.POST.get('rating')
        
        is_for_worker = False
        if request.user.is_authenticated and request.user.customer:
            is_for_worker = True
        
        Feedback.objects.create(
            name=name,
            feedback=feedback_text,
            rating=rating,
            is_for_worker=is_for_worker
        )
        
        messages.success(request, 'Thank you for your feedback!')
        return redirect('feedback')
    
    customer_feedbacks = Feedback.objects.filter(is_for_worker=True)
    worker_feedbacks = Feedback.objects.filter(is_for_worker=False)
    
    return render(request, 'Feedback.html', {
        'customer_feedbacks': customer_feedbacks,
        'worker_feedbacks': worker_feedbacks
    })


def add_customer(request):
    if request.method == "POST":
        username = request.POST.get("username")
        phone_number = request.POST.get("phone")
        address = request.POST.get("address")
        city = request.POST.get("city")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            messages.error(request,"Username is already Taken. Try different username")
            return redirect("register")
        

      
        if Customer.objects.filter(phone_number=phone_number).exists():
            return HttpResponse("<script>alert('Phone number already registered'); </script>")
        
        user = User.objects.create_user(username=username, password=password)

        Customer.objects.create(user=user, phone_number=phone_number, address=address, city=city)


        return HttpResponse("<script>alert('Registration successful'); window.location.href='/login';</script>")

    return HttpResponse("<script>alert('Not Acceptable'); window.location.href='/login';</script>")


def add_worker(request):
    if request.method == "POST":
        username = request.POST.get("username")
        phone_number = request.POST.get("phone_number")
        city = request.POST.get("city")
        field = request.POST.get("field")
        experience = request.POST.get("experience")
        fees = request.POST.get("fees", 500)  # Default to 500 if not provided
        password = request.POST.get("password")


        if User.objects.filter(username=username).exists():
            return HttpResponse("<script>alert('Username already taken!'); window.history.back();</script>")

       
        if Worker.objects.filter(phone_number=phone_number).exists():
            return HttpResponse("<script>alert('Phone number already registered!'); window.history.back();</script>")

        
        user = User.objects.create_user(username=username, password=password)
        user.save()

        
        Worker.objects.create(
            user=user,
            phone_number=phone_number,
            city=city,
            field=field,
            experience=int(experience),
            fees=float(fees)
        )

        return HttpResponse("<script>alert('Worker registered successfully!'); window.location.href='/login';</script>")

    return HttpResponse("<script>alert('Invalid request!'); window.location.href='/login'</script>")



def worker_list(request, category):
    workers = Worker.objects.filter(field=category) 
    return render(request, 'WorkerList.html', {'workers': workers, 'category': category})


def login_userr(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            auth_login(request, user)
            return redirect('home')  
        else:
            return HttpResponse("<script>alert('Invalid username or password'); window.location='/login';</script>")
    
    return render(request, 'Login.html')

def profile(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'profile.html', {'user': request.user})

def logout_view(request):
    logout(request)
    return redirect('login')

# def RequestWorker(request):
#     if request.method =="POST":
#         if request.user.is_authenticated:
#             cust_id = user.username
#             worker_id = request.worker.username
#             service = request.worker.service

#             Booking.objects.create(
#             customer = cust_id,
#             worker = worker_id,
#             service_name = service,
#             )


def edit_profile(request):
    user = request.user    
    customer = Customer.objects.filter(user=user).first()  #here we are using first for avoiding exceptions becaus .get() may give exceptions and if no found then it will return none instead of exception
    worker = Worker.objects.filter(user=user).first()

    if request.method == "POST":
        phone_number = request.POST.get("phone_number")
        city = request.POST.get("city")

        if customer:
            address = request.POST.get("address")
            customer.phone_number = phone_number
            customer.city = city
            customer.address = address
            customer.save()

        
        if worker:
            field = request.POST.get("field")
            experience = request.POST.get("experience")
            fees = request.POST.get("fees")

            worker.phone_number = phone_number
            worker.city = city
            worker.field = field
            worker.experience = int(experience)  
            worker.fees = float(fees)  
            worker.save()

        return redirect("profile")  
    return render(request, "edit_profile.html", {"customer": customer, "worker": worker})
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def request_worker(request):
    if request.method == "POST":
        if not request.user.is_authenticated:
            return HttpResponse("<script>alert('You must be logged in to appoint a worker!'); window.location.href='/login';</script>")

        customer = Customer.objects.filter(user=request.user).first()
        if not customer:
            return HttpResponse("<script>alert('Only customers can appoint a worker!'); window.history.back();</script>")

        worker_id = request.POST.get("worker_id")
        if not worker_id:
            return HttpResponse("<script>alert('Invalid worker selection!'); window.history.back();</script>")

        worker = Worker.objects.get(user_id=worker_id)

        Booking.objects.create(customer=customer, worker=worker, payment_status="Pending", request_status="Pending")

        return HttpResponse("<script>alert('Worker appointed successfully!'); window.location.href = document.referrer;</script>")

    return redirect("category")
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def see_requests(request):
    if Customer.objects.filter(user=request.user).exists():
       
        customer = Customer.objects.get(user=request.user)
        bookings = Booking.objects.filter(
            customer=customer,
        ).exclude(payment_status="Completed").exclude(request_status="Rejected") #exclude because we remove requests which are rejected and payment is comleted

        return render(request, 'see_requests.html', {'bookings': bookings, 'user_type': 'customer'})

    elif Worker.objects.filter(user=request.user).exists():

        worker = Worker.objects.get(user=request.user)
        bookings = Booking.objects.filter(
            worker=worker,
            request_status="Pending"  
        ).exclude(payment_status="Completed")  

        return render(request, 'see_requests.html', {'bookings': bookings, 'user_type': 'worker'})

    return redirect('home') 



def update_request_status(request, booking_id, status):
    booking = Booking.objects.filter(id=booking_id).first()

    if booking:
        worker = Worker.objects.filter(user=request.user).first()
        
        if worker and booking.worker == worker:  
            booking.request_status = status
            booking.save()

    return redirect('see_requests')




def payment_successful(request, booking_id):
    booking = Booking.objects.filter(id=booking_id).first()

    if booking and booking.worker.user == request.user:
        booking.payment_status = "Completed"
        booking.save() 

        worker = booking.worker
        worker.service_count += 1
        worker.save()

    return redirect('see_requests')


def see_pending_accepted_work(request):
    worker = Worker.objects.filter(user=request.user).first()

    if worker:
        bookings = Booking.objects.filter(worker=worker, request_status="Accepted", payment_status="Pending")
        return render(request, 'pending_work.html', {'bookings': bookings})

    return redirect('home')


def history(request):
    user = request.user

    if Booking.objects.filter(customer__user=user).exists():
       
        bookings = Booking.objects.filter(
            customer__user=user,
            request_status="Accepted",
            payment_status="Completed"
        )
        
        total_bookings = bookings.count()
        total_spent = sum(booking.worker.fees for booking in bookings)
        
        return render(request, 'history.html', {
            'bookings': bookings, 
            'user_type': 'customer',
            'total_bookings': total_bookings,
            'total_spent': total_spent
        })

    elif Booking.objects.filter(worker__user=user).exists():

        bookings = Booking.objects.filter(
            worker__user=user,
            request_status="Accepted",
            payment_status="Completed"
        )
        
        total_bookings = bookings.count()
        total_earned = sum(booking.worker.fees for booking in bookings)
        
        return render(request, 'history.html', {
            'bookings': bookings, 
            'user_type': 'worker',
            'total_bookings': total_bookings,
            'total_earned': total_earned
        })

    return redirect('home')


def rate_worker(request, booking_id):
    if request.method == "POST":
        booking = Booking.objects.filter(id=booking_id).first()

        if booking and booking.customer.user == request.user and booking.payment_status == "Completed":
            rating = request.POST.get("rating")

            if rating:

                booking.rating = float(rating)
                booking.save()

                worker = booking.worker
                completed_bookings = Booking.objects.filter(worker=worker, payment_status="Completed")

                total_ratings = 0
                count = 0

                for b in completed_bookings:
                    total_ratings += b.rating
                    count += 1

                if count > 0:
                    new_avg_rating = total_ratings / count
                    worker.rating = round(new_avg_rating, 2)  
                    worker.save()

    return redirect('history')


def submit_feedback(request):
    if request.method == "POST":
        name = request.user.username  
        feedback_text = request.POST.get("feedback")
        rating = request.POST.get("rating")

        Feedback.objects.create(
            user=request.user,
            name=name,
            feedback=feedback_text,
            rating=int(rating),
        )

        return redirect("feedback") 

    return render(request, "feedback.html")

def cancel_request(request, booking_id):
    if not request.user.is_authenticated:
        return HttpResponse("<script>alert('Please login first!'); window.location.href='/login';</script>")

    booking = Booking.objects.filter(id=booking_id).first()
    if booking and booking.customer.user == request.user and booking.request_status == "Pending":
        booking.request_status = "Rejected"
        booking.save()
        return HttpResponse("<script>alert('Request cancelled successfully!'); window.location.href='/see-requests';</script>")
    
    return HttpResponse("<script>alert('Invalid request!'); window.history.back();</script>")
