from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),  # Home page
    path('donate/', views.donate_view, name='donate'),  # Donation form (POST handler)
    path('donation-form/', views.donation_form, name='donation_form'),  # Alternative form page
    path('success/', views.success, name='success'),  # Success page
    path('help_request/', views.help_request, name='help_request'),
    path('help/', views.help_request, name='help_request'),
    path('help_success/', views.help_success, name='help_success'),
]