from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Client

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'currency']

        labels = {
            'name': 'Nombre Completo',
            'account_balance': 'Saldo Inicial',
            'currency': 'Moneda',
        }

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Juan Pérez'}),
            'account_balance': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 50000'}),
            'currency': forms.Select(attrs={'class': 'form-select'}), 
        }

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})