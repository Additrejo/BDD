from behave import given, when, then
from puerta import Puerta


@given("una puerta nueva")
def paso_puerta_nueva(context):
    context.puerta = Puerta()


@when("abro la puerta")
def paso_abrir(context):
    context.puerta.abrir()


@when("cierro la puerta")
def paso_cerrar(context):
    context.puerta.cerrar()


@when("bloqueo la puerta")
def paso_bloquear(context):
    context.puerta.bloquear()


@when("desbloqueo la puerta")
def paso_desbloquear(context):
    context.puerta.desbloquear()


@then("la puerta debe estar abierta")
def paso_verificar_abierta(context):
    assert context.puerta.abierta is True


@then("la puerta debe estar cerrada")
def paso_verificar_cerrada(context):
    assert context.puerta.abierta is False


@then("la puerta no debe estar bloqueada")
def paso_verificar_no_bloqueada(context):
    assert context.puerta.bloqueada is False


@then("el intento de apertura debe ser rechazado")
def paso_verificar_rechazo(context):
    assert context.puerta.ultimo_intento_fallido is True