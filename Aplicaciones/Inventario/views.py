from django.shortcuts import render, redirect
from .models import Producto
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.db.models import Q 


# ─── Login / Auth views ────────────────────────────────────────────────────────

def login_view(request):
    if request.user.is_authenticated:
        return redirect('/inventario/')

    if request.method == 'POST':
        username = request.POST.get('txtUsuario')
        password = request.POST.get('txtPassword')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('/inventario/')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')

    return render(request, 'login.html')


def registro_view(request):
    if request.user.is_authenticated:
        return redirect('/inventario/')

    if request.method == 'POST':
        username   = request.POST.get('txtUsuario')
        email      = request.POST.get('txtEmail')
        password1  = request.POST.get('txtPassword1')
        password2  = request.POST.get('txtPassword2')

        if password1 != password2:
            messages.error(request, 'Las contraseñas no coinciden.')
        elif User.objects.filter(username=username).exists():
            messages.error(request, f"El usuario '{username}' ya existe.")
        elif len(password1) < 8:
            messages.error(request, 'La contraseña debe tener al menos 8 caracteres.')
        else:
            User.objects.create_user(username=username, email=email, password=password1)
            messages.success(request, '¡Cuenta creada! Ahora puedes iniciar sesión.')
            return redirect('/')

    return render(request, 'registro.html')


def logout_view(request):
    logout(request)
    return redirect('/')


# ─── Inventario views ──────────────────────────────────────────────────────────

@login_required(login_url='/')
def home(request):
    q = request.GET.get('q', '')

    productos = Producto.objects.all()

    if q:
        productos_nombre_codigo = productos.filter(
            Q(nombre__icontains=q) |
            Q(codigo__icontains=q)
        )

        try:
            productos_precio = Producto.objects.filter(precio=float(q))
            productos = (productos_nombre_codigo | productos_precio).distinct()
        except ValueError:
            productos = productos_nombre_codigo

    return render(
        request,
        "gestionInventario.html",
        {
            "productos": productos
        }
    ) 


@login_required(login_url='/')
def registrarProducto(request):
    codigo = request.POST['txtCodigo']
    nombre = request.POST['txtNombre']
    precio = request.POST['numPrecio']

    if Producto.objects.filter(codigo=codigo).exists():
        messages.error(request, f"Error: Ya existe un producto registrado con el código '{codigo}'.")
        return redirect('/inventario/')

    Producto.objects.create(
        codigo=codigo,
        nombre=nombre,
        precio=precio,
    )

    return redirect('/inventario/')


@login_required(login_url='/')
def edicionProducto(request, codigo):
    producto = Producto.objects.get(codigo=codigo)
    return render(request, "edicionProducto.html", {"producto": producto})


@login_required(login_url='/')
def editarProducto(request):
    codigo     = request.POST['txtCodigo']
    nombre     = request.POST['txtNombre']
    precio     = request.POST['numPrecio']
    existencia = request.POST['numExistencia']

    producto            = Producto.objects.get(codigo=codigo)
    producto.nombre     = nombre
    producto.precio     = precio
    producto.existencia = existencia
    producto.save()

    return redirect('/inventario/')


@login_required(login_url='/')
def eliminarProducto(request, codigo):
    producto = Producto.objects.get(codigo=codigo)
    producto.delete()
    return redirect('/inventario/')


@login_required(login_url='/')
def comprarProducto(request, codigo):
    producto = Producto.objects.get(codigo=codigo)
    return render(request, "comprarProducto.html", {"producto": producto})


@login_required(login_url='/')
def guardarCompra(request):
    codigo           = request.POST['txtCodigo']
    cantidad_comprada = int(request.POST['numCantidad'])

    producto            = Producto.objects.get(codigo=codigo)
    producto.existencia = producto.existencia + cantidad_comprada
    producto.save()

    return redirect('/inventario/')


@login_required(login_url='/')
def venderProducto(request, codigo):
    producto = Producto.objects.get(codigo=codigo)
    return render(request, "venderProducto.html", {"producto": producto})


@login_required(login_url='/')
def guardarVenta(request):
    codigo            = request.POST['txtCodigo']
    cantidad_a_vender = int(request.POST['numCantidad'])

    producto = Producto.objects.get(codigo=codigo)

    if cantidad_a_vender > producto.existencia:
        messages.error(request, f"Error: No puedes vender {cantidad_a_vender} unidades. Solo hay {producto.existencia} en existencia.")
        return redirect(f'/venderProducto/{codigo}')

    producto.existencia = producto.existencia - cantidad_a_vender
    producto.save()

    return redirect('/inventario/')
