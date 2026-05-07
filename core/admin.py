
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Customer, Agent, Policy, PolicyHolder, Hospital, Claim, Payment

admin.site.register(User, UserAdmin)
admin.site.register(Customer)
admin.site.register(Agent)
admin.site.register(Policy)
admin.site.register(PolicyHolder)
admin.site.register(Hospital)
admin.site.register(Claim)
admin.site.register(Payment)
