# PROYECTO MÓDULO 7: Alke Wallet - Aplicación Web Full Stack (Django & PostgreSQL)

Aplicación web Full Stack desarrollada con el framework Django (Python) y base de datos PostgreSQL para la gestión de finanzas personales. Este proyecto representa la evaluación final y unificadora del Bootcamp, integrando un backend relacional robusto, operaciones CRUD completas, lógica transaccional y una interfaz de usuario dinámica y responsiva.

## Sobre el proyecto
Este proyecto marca la evolución definitiva desde una interfaz simulada con JavaScript (LocalStorage) hacia una arquitectura cliente-servidor real. Alke Wallet es una billetera digital donde los usuarios pueden registrarse, administrar sus fondos, realizar depósitos y transferir dinero a otros clientes de la plataforma. El enfoque principal de esta fase es el dominio del ORM de Django, la persistencia de datos en PostgreSQL, la seguridad de rutas, el control de acceso (Autenticación/Autorización) y el manejo de relaciones complejas en bases de datos relacionales.

## Funciones Principales
El ecosistema de Alke Wallet ofrece las siguientes capacidades operativas:

* **Gestión de Base de Datos (PostgreSQL):** Persistencia de datos mediante el ORM de Django con modelos relacionales (`User`, `Client`, `Currency`, `Transaction`), incluyendo llaves foráneas (`ForeignKey`) y relaciones uno a uno (`OneToOneField`).
* **Operaciones CRUD Administrativas:** Un Backoffice protegido y exclusivo para el Staff (Administradores) que permite Crear, Leer, Actualizar y Eliminar perfiles de clientes directamente desde la interfaz, sin usar el Django Admin clásico.
* **Lógica Financiera Transaccional:** Motor de procesamiento de fondos que permite depósitos y transferencias entre usuarios con validaciones de saldo (evitando sobregiros) y generación automática de comprobantes históricos.
* **Sistema de Autenticación y Registro:** Creación de cuentas reales con contraseñas encriptadas utilizando formularios personalizados (`CustomUserCreationForm`) e inicio/cierre de sesión seguros.
* **Autorización y Seguridad:** Protección de rutas sensibles mediante decoradores (`@login_required`) para usuarios estándar, y restricciones de acceso estricto al Backoffice mediante verificación de roles (`request.user.is_staff`), apoyado por pantallas de Error 403 y 404 personalizadas.
* **Interfaz Dinámica (DRY & UI/UX):** Fusión total del frontend (Bootstrap 5) con el backend, inyectando variables de contexto y clases CSS directamente en los formularios desde Python (`widgets`), y manteniendo una arquitectura modular con herencia de plantillas (`{% extends %}`).

## Instalación y Uso
Para ejecutar la aplicación en un entorno local, siga estos pasos:

1. Clonar el repositorio en su máquina local:
   `git clone https://github.com/JoaquinaPino/alke-wallet-django-orm.git`
2. Asegurarse de tener Python 3.x y el motor de base de datos PostgreSQL instalados.
3. Crear una base de datos en PostgreSQL llamada `alkewallet`.
4. Entrar a la carpeta raíz del proyecto:
   `cd alke-wallet-django`
5. Crear y activar un entorno virtual:
   * Windows: `python -m venv venv` seguido de `venv\Scripts\activate`
   * Mac/Linux: `python3 -m venv venv` seguido de `source venv/bin/activate`
6. Instalar las dependencias del proyecto (Django y Psycopg2):
   `pip install django psycopg2`
7. Ejecutar las migraciones para construir las tablas en PostgreSQL:
   `python manage.py makemigrations`
   `python manage.py migrate`
8. (Opcional) Crear un superusuario para acceder al Backoffice:
   `python manage.py createsuperuser`
9. Iniciar el servidor de desarrollo:
   `python manage.py runserver`
10. Abrir el navegador e ingresar a: `http://127.0.0.1:8000/`

## Credenciales de Prueba
Para facilitar la revisión y evaluación de las funcionalidades de la billetera, se han configurado las siguientes cuentas de prueba:

* **Administrador (Acceso total al Backoffice/CRUD):**
    * **Usuario:** `alkeadmin`
    * **Contraseña:** `123`

* **Cliente 1 (Emisor de prueba):**
    * **Usuario:** `jc.bodoque`
    * **Contraseña:** `tormenta123`

* **Cliente 2 (Receptor de prueba):**
    * **Usuario:** `jj.harry`
    * **Contraseña:** `31minutos`

> **Nota:** El sistema permite la creación de nuevos usuarios mediante el formulario de registro, pero estas cuentas ya cuentan con historiales y configuraciones listas para testear transferencias y depósitos.

## Estructura del Código
El proyecto sigue el patrón MVT de Django con una separación estricta de responsabilidades:

* **alke_wallet/**: Configuración global del proyecto, conexión a PostgreSQL y enrutador principal.
* **web/**: Aplicación principal de la billetera.
    * `models.py`: Arquitectura de la base de datos (Clases transformadas a tablas SQL).
    * `views.py`: Controladores con la lógica de negocio, validaciones financieras y renderizado.
    * `forms.py`: Formularios de Django personalizados con inyección de clases de Bootstrap.
    * `urls.py`: Enrutador específico de vistas públicas y protegidas.
* **templates/**: Capa de presentación (Frontend) con sistema de herencia.
    * `web/base.html`: Esqueleto maestro.
    * `403.html` / `404.html`: Páginas de manejo de excepciones y seguridad.
* **static/**: Archivos estáticos centralizados (CSS nativo e imágenes).

## Desafíos Técnicos
Durante el desarrollo del proyecto final se superaron los siguientes retos de ingeniería:
* **Transición de JS a Python:** Desconexión y eliminación de código heredado (`LocalStorage` y DOM manipulation) para migrar toda la fuente de verdad y cálculos matemáticos hacia el servidor y PostgreSQL.
* **Relaciones Bidireccionales:** Construcción del modelo `Transaction` para identificar y diferenciar a los emisores y receptores (`sender_client`, `receiver_client`), permitiendo listar historiales precisos con formatos condicionales en las plantillas (Entradas vs. Salidas).
* **Sobrescritura de Formularios Nativos:** Extensión del `UserCreationForm` nativo de Django para inyectar atributos visuales de Bootstrap directamente desde el backend, logrando una interfaz de registro profesional y unificada sin escribir HTML repetitivo.

## Demostración
Puede ver una demostración funcional de la navegación, registro, operaciones financieras y uso del panel administrativo en el siguiente enlace:
[Link directo a YouTube](https://youtu.be/9IIUxFBvvwk)

---
**Autor:** Joaquina Pino
**Curso:** Python Full Stack - Proyecto Final (Módulo 7)