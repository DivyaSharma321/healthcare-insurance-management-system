from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Customer, PolicyHolder, Claim, Payment, Policy, Hospital

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'role', 'first_name', 'last_name')

class CustomerProfileForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ('dob', 'address', 'phone_number')

class PolicyForm(forms.ModelForm):
    class Meta:
        model = Policy
        fields = '__all__'

class ClaimForm(forms.ModelForm):
    class Meta:
        model = Claim
        fields = ('holder', 'hospital', 'claim_amount', 'description')

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ('holder', 'amount', 'payment_method')

class HospitalForm(forms.ModelForm):
    class Meta:
        model = Hospital
        fields = '__all__'
