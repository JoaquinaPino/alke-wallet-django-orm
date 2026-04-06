from django.db import models
from django.contrib.auth.models import User

class Currency(models.Model):
    currency = models.CharField(max_length=5, primary_key=True)
    currency_name = models.CharField(max_length=100)
    currency_symbol = models.CharField(max_length=5)
    currency_code = models.CharField(max_length=3)

    def __str__(self):
        return f"{self.currency_name} | {self.currency_symbol} | {self.currency_code}"

class Client(models.Model):
    client = models.CharField(max_length=5, primary_key=True)
    name = models.CharField(max_length=100)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    account_balance = models.IntegerField()
    currency = models.ForeignKey(Currency, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class Transaction(models.Model):
    transaction = models.CharField(max_length=5, primary_key=True) 
    sender_client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='sent_transactions')
    receiver_client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='recieved_trasaction')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_date = models.DateTimeField(auto_now_add=True)
    currency = models.ForeignKey(Currency, on_delete=models.CASCADE)

