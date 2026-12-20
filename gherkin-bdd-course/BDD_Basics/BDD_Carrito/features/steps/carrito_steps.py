from behave import given, when, then
from carrito import Carrito


@given("un carrito vacío")
def paso_carrito_vacio(context):
    context.carrito = Carrito()


@when('agrego {cantidad:d} "{nombre}" con precio {precio:d}')
def paso_agregar(context, cantidad, nombre, precio):
    context.carrito.agregar(nombre, precio, cantidad)


@when('quito "{nombre}"')
def paso_quitar(context, nombre):
    context.carrito.quitar(nombre)


@then("el total debe ser {esperado:d}")
def paso_verificar_total(context, esperado):
    assert context.carrito.total() == esperado, (
        f"Se esperaba total {esperado}, pero es {context.carrito.total()}"
    )


@then("el carrito debe tener {esperado:d} artículos")
def paso_verificar_articulos(context, esperado):
    real = context.carrito.cantidad_articulos()
    assert real == esperado, f"Se esperaban {esperado} artículos, pero hay {real}"