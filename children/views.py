from django.shortcuts import render, redirect
from .forms import DonationForm,HelpRequestForm
from .models import HelpRequest


def index(request):
    return render(request, 'children/index.html')


def donate_view(request):
    if request.method == 'POST':
        # Handle form submission
        form = DonationForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'children/success.html', {
                'name': form.cleaned_data['name']
            })
    else:
        # GET request - show empty form
        form = DonationForm()

    return render(request, 'children/donate.html', {'form': form})


def success(request):
    return render(request, 'children/success.html')


def donation_form(request):
    # Alternative form view if needed
    return render(request, 'children/donation_form.html')


def help_request(request):
    if request.method == 'POST':
        form = HelpRequestForm(request.POST)
        if form.is_valid():
            help_request = form.save()
            request.session['applicant_name'] = help_request.full_name
            request.session['request_id'] = help_request.id
            return redirect('help_success')
    else:
        form = HelpRequestForm()

    return render(request, 'children/help_request.html', {'form': form})


def help_success(request):
    applicant_name = request.session.get('applicant_name', 'Applicant')
    request_id = request.session.get('request_id', '')

    # Clear session data
    if 'applicant_name' in request.session:
        del request.session['applicant_name']
    if 'request_id' in request.session:
        del request.session['request_id']

    return render(request, 'children/help_success.html', {
        'name': applicant_name,
        'request_id': request_id
    })