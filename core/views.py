
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from .models import Policy, Hospital, Claim, PolicyHolder, Payment
from .forms import CustomUserCreationForm, ClaimForm, PaymentForm
from django.contrib import messages

def home(request):
    return render(request, 'core/home.html')

def about(request):
    return render(request, 'core/about.html')

def service(request):
    return render(request, 'core/service.html')

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful.')
            return redirect('dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def dashboard(request):
    if request.user.role == 'Admin':
        users_count = 0
        policies_count = Policy.objects.count()
        claims_count = Claim.objects.count()
        return render(request, 'core/dashboard_admin.html', {
            'policies_count': policies_count,
            'claims_count': claims_count,
        })
    elif request.user.role == 'Customer':
        return render(request, 'core/dashboard_customer.html')
    return render(request, 'core/home.html')

@login_required
def policy_list(request):
    policies = Policy.objects.all()
    return render(request, 'core/policy_list.html', {'policies': policies})

@login_required
def claim_management(request):
    claims = Claim.objects.all()
    return render(request, 'core/claim_management.html', {'claims': claims})

@login_required
def hospital_list(request):
    hospitals = Hospital.objects.all()
    return render(request, 'core/hospital_list.html', {'hospitals': hospitals})

@login_required
def apply_claim(request):
    if request.method == 'POST':
        form = ClaimForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Claim applied successfully!')
            return redirect('claim_management')
    else:
        form = ClaimForm()
    return render(request, 'core/apply_claim.html', {'form': form})
