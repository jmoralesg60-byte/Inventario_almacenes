from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('registro/', views.registro_view, name='registro'),
    path('logout/', views.logout_view, name='logout'),

    path('inventario/', views.home, name='inventario'),

    path('registrarProducto/', views.registrarProducto),
    path('edicionProducto/<codigo>', views.edicionProducto),
    path('editarProducto/', views.editarProducto),
    path('eliminarProducto/<codigo>', views.eliminarProducto),
    path('comprarProducto/<codigo>', views.comprarProducto),
    path('guardarCompra/', views.guardarCompra),
    path('venderProducto/<codigo>', views.venderProducto),
    path('guardarVenta/', views.guardarVenta),
]
