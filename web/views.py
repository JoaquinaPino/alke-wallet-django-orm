from .forms import ClientForm, CustomUserCreationForm
import random
from django.contrib.auth import logout
from django.shortcuts import render, redirect, get_object_or_404
from .forms import ClientForm
from .models import Client, Transaction
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import logout

def create_client(request):
    if request.method == 'POST':
        user_form = CustomUserCreationForm(request.POST)
        client_form = ClientForm(request.POST)
        
        if user_form.is_valid() and client_form.is_valid():
            nuevo_usuario = user_form.save()
            
            nuevo_cliente = client_form.save(commit=False)
            nuevo_cliente.user = nuevo_usuario
            nuevo_cliente.account_balance = 0
            nuevo_cliente.client = str(random.randint(10000, 99999))
            nuevo_cliente.save()
            
            return redirect('login')
    else:
        user_form = CustomUserCreationForm()
        client_form = ClientForm()
    
    return render(request, 'web/create_client.html', {'user_form': user_form, 'client_form': client_form})

@login_required(login_url='login')
def listar_clientes(request):
    if not request.user.is_staff:
        return render(request, '403.html')
    clientes = Client.objects.all() 
    
    return render(request, 'web/listar_clientes.html', {'clientes': clientes})

@login_required(login_url='login')
def editar_cliente(request, pk): 
    if not request.user.is_staff:
        return render(request, '403.html')
    
    cliente = get_object_or_404(Client, pk=pk)
    
    if request.method == 'POST':
        form = ClientForm(request.POST, instance=cliente)

        if form.is_valid():
            form.save() 
            return redirect('listar-cliente')
    else:
        form = ClientForm(instance=cliente)
        
    return render(request, 'web/editar_cliente.html', {'form': form})

@login_required(login_url='login')
def eliminar_cliente(request, pk):
    if not request.user.is_staff:
        return render(request, '403.html')
    cliente = get_object_or_404(Client, pk=pk)
    
    if request.method == 'POST':
        cliente.delete()
        return redirect('listar-cliente')
        
    return render(request, 'web/eliminar_cliente.html', {'cliente': cliente})

# --- VISTAS DEL FRONTEND ---

def index(request):
    return render(request, 'web/index.html')

@login_required(login_url='login')
def menu(request):
    if not hasattr(request.user, 'client'):
        messages.error(request, "Esta cuenta no existe o su billetera fue eliminada.")
        logout(request) 
        return redirect('login')
    
    cliente_actual = request.user.client
    return render(request, 'web/menu.html', {'cliente': cliente_actual})

@login_required(login_url='login')
def deposit(request):

    if not hasattr(request.user, 'client'):
        messages.error(request, "Esta cuenta no existe o su billetera fue eliminada.")
        logout(request) 
        return redirect('login')
    
    cliente_actual = request.user.client
    
    if request.method == 'POST':
        monto_ingresado = int(request.POST.get('monto'))
        cliente_actual.account_balance += monto_ingresado
        cliente_actual.save()
        
        nuevo_id = str(Transaction.objects.count() + 1).zfill(5)
        Transaction.objects.create(
            transaction=nuevo_id,
            sender_client=cliente_actual, 
            receiver_client=cliente_actual, 
            amount=monto_ingresado,
            currency=cliente_actual.currency
        )
        return redirect('menu')
    return render(request, 'web/deposit.html', {'cliente': cliente_actual})

@login_required(login_url='login')
def sendmoney(request):

    if not hasattr(request.user, 'client'):
        messages.error(request, "Esta cuenta no existe o su billetera fue eliminada.")
        logout(request) 
        return redirect('login')
    
    cliente_actual = request.user.client
    contactos = Client.objects.exclude(pk=cliente_actual.pk)

    if request.method == 'POST':
        monto = int(request.POST.get('monto'))
        receiver_id = request.POST.get('receiver_id')
        destinatario = get_object_or_404(Client, pk=receiver_id)

        if monto <= cliente_actual.account_balance:
            cliente_actual.account_balance -= monto
            cliente_actual.save()
            
            destinatario.account_balance += monto
            destinatario.save()
            
            nuevo_id_transaccion = str(Transaction.objects.count() + 1).zfill(5) 
            
            Transaction.objects.create(
                transaction=nuevo_id_transaccion,
                sender_client=cliente_actual,
                receiver_client=destinatario,
                amount=monto,
                currency=cliente_actual.currency
            )
            
            return redirect('menu')
        else:
            # Futuro: agregar un mensaje de error por saldo insuficiente
            pass 
            
    return render(request, 'web/sendmoney.html', {'cliente': cliente_actual, 'contactos': contactos})

@login_required(login_url='login')
def transactions(request):

    if not hasattr(request.user, 'client'):
        messages.error(request, "Esta cuenta no existe o su billetera fue eliminada.")
        logout(request) 
        return redirect('login')
    
    cliente_actual = request.user.client
    
    historial = Transaction.objects.filter(
        Q(sender_client=cliente_actual) | Q(receiver_client=cliente_actual)
    ).order_by('-transaction_date')
    
    return render(request, 'web/transactions.html', {
        'cliente': cliente_actual,
        'historial': historial
    })

def logout_user(request):
    logout(request) 
    return redirect('index') 