import os
import django
from datetime import date, timedelta
import sys

# Change to exactly match the path and settings
sys.path.append(r"c:\Users\HP\Desktop\Healthcare_Project\insurance_project")
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from core.models import User, Customer, Policy, PolicyHolder, Hospital

# Add Hospitals
hospitals_data = [
    {"name": "Mayo Clinic", "address": "200 First St. SW", "city": "Rochester", "contact_number": "1234567890", "network_status": "In-Network"},
    {"name": "Cleveland Clinic", "address": "9500 Euclid Ave", "city": "Cleveland", "contact_number": "1234567891", "network_status": "In-Network"},
    {"name": "Massachusetts General", "address": "55 Fruit St", "city": "Boston", "contact_number": "1234567892", "network_status": "Out-of-Network"},
    {"name": "AIIMS", "address": "Ansari Nagar", "city": "New Delhi", "contact_number": "1234567893", "network_status": "In-Network"},
    {"name": "Apollo Hospitals", "address": "Greams Lane", "city": "Chennai", "contact_number": "1234567894", "network_status": "In-Network"}
]

for hd in hospitals_data:
    obj, created = Hospital.objects.get_or_create(name=hd["name"], defaults=hd)

# Add Policies
policies_data = [
    {"policy_name": "Premium Health", "description": "Full coverage for premium users", "premium_amount": 500.00, "coverage_amount": 100000.00, "duration_months": 12},
    {"policy_name": "Basic Health", "description": "Basic coverage for emergencies", "premium_amount": 100.00, "coverage_amount": 20000.00, "duration_months": 12}
]
policies = []
for pd in policies_data:
    p, created = Policy.objects.get_or_create(policy_name=pd["policy_name"], defaults=pd)
    policies.append(p)

# Add Users & Customers
users_data = [
    {"username": "johndoe", "email": "john@example.com", "first_name": "John", "last_name": "Doe", "role": "Customer"},
    {"username": "janesmith", "email": "jane@example.com", "first_name": "Jane", "last_name": "Smith", "role": "Customer"}
]
customers = []
for ud in users_data:
    if not User.objects.filter(username=ud["username"]).exists():
        u = User.objects.create_user(username=ud['username'], email=ud['email'], password='password123', first_name=ud['first_name'], last_name=ud['last_name'], role=ud['role'])
        c = Customer.objects.create(user=u, dob=date(1990, 1, 1), address="123 Main St", phone_number="5551234567")
        customers.append(c)
    else:
        u = User.objects.get(username=ud["username"])
        if hasattr(u, 'customer'):
            customers.append(u.customer)

# Add Policy Holders
if policies and customers:
    p1 = policies[0]
    p2 = policies[1]
    PolicyHolder.objects.get_or_create(customer=customers[0], policy=p1, defaults={"start_date": date.today(), "end_date": date.today() + timedelta(days=365), "status": "Active"})
    if len(customers) > 1:
        PolicyHolder.objects.get_or_create(customer=customers[1], policy=p2, defaults={"start_date": date.today(), "end_date": date.today() + timedelta(days=365), "status": "Active"})

print("Data populated successfully.")
