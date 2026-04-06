from django.contrib import admin
from .models import Currency, Client, Transaction

admin.site.register(Currency)
admin.site.register(Client)
admin.site.register(Transaction)
