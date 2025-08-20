from django.urls import path
from django.urls import include
from . import views

urlpatterns = [

    path('',views.home,name = 'home'),

    path('register/',views.register,name = 'register'),
    path('login/',views.login, name = 'login'),
    path('reg_worker',views.reg_worker,name = 'reg_worker'),
    path('feedback/',views.feedback,name='feedback'),
    path('submit-feedback/',views.feedback,name='submit_feedback'),
    path('cnt/',views.cnt,name='cnt'),

    path('add_worker/',views.add_worker,name='add_worker'),
    path('add_customer/',views.add_customer,name='add_customer'),

    path('category',views.category, name = 'category'),
    path('workers/<str:category>/', views.worker_list, name='worker_list'),
    path('request-worker/', views.request_worker, name='request_worker'),
    
    
    path('login/submit/', views.login_userr, name='login_userr'), 
    path('logout/', views.logout_view, name='logout'),
    
    path('profile/',views.profile,name='profile'), 
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('see-requests/', views.see_requests, name='see_requests'),
    path('update-request/<int:booking_id>/<str:status>/', views.update_request_status, name='update_request_status'),

    path('pending-work/', views.see_pending_accepted_work, name='see_pending_accepted_work'),
    path('payment-successful/<int:booking_id>/', views.payment_successful, name='payment_successful'),

    path('history/', views.history, name='history'),
    path('rate-worker/<int:booking_id>/', views.rate_worker, name='rate_worker'),

    path('submit_feedback/', views.submit_feedback, name='submit_feedback'),
    path('cancel_request/<int:booking_id>/', views.cancel_request, name='cancel_request'),

]