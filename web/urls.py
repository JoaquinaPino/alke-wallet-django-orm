from django.urls import path
from django.contrib.auth.views import LoginView
from . import views

urlpatterns = [
    # Rutas CRUD
    path('crear-cliente/', views.create_client, name='crear-cliente'),
    path('listar-clientes/', views.listar_clientes, name='listar-cliente'),
    path('editar-cliente/<str:pk>/', views.editar_cliente, name='editar-cliente'),
    path('eliminar-cliente/<str:pk>/', views.eliminar_cliente, name='eliminar-cliente'),
    
    # Rutas del Frontend
    path('', views.index, name='index'),
    path('login/', LoginView.as_view(template_name='web/login.html', next_page='menu'), name='login'),
    path('menu/', views.menu, name='menu'),
    path('deposit/', views.deposit, name='deposit'),
    path('sendmoney/', views.sendmoney, name='sendmoney'),
    path('transactions/', views.transactions, name='transactions'),
    path('logout/', views.logout_user, name='logout'),
]