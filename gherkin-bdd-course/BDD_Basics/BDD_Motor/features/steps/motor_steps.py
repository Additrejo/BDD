from behave import given, when, then
from motor import Motor


@given("un motor nuevo")
def paso_motor_nuevo(context):
    context.motor = Motor()


@when("enciendo el motor")
def paso_encender(context):
    context.motor.encender()


@when("apago el motor")
def paso_apagar(context):
    context.motor.apagar()


@when("acelero el motor")
def paso_acelerar(context):
    context.motor.acelerar()


@when("acelero el motor {veces:d} veces")
def paso_acelerar_varias(context, veces):
    for _ in range(veces):
        context.motor.acelerar()


@then("el motor debe estar encendido")
def paso_verificar_encendido(context):
    assert context.motor.encendido is True


@then("el motor debe estar apagado")
def paso_verificar_apagado(context):
    assert context.motor.encendido is False


@then("las RPM deben ser {esperadas:d}")
def paso_verificar_rpm(context, esperadas):
    assert context.motor.rpm == esperadas, (
        f"Se esperaban {esperadas} RPM, pero son {context.motor.rpm}"
    )