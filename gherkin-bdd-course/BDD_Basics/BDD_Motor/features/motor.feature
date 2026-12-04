# language: es
Característica: Control básico de un motor
  Como técnico de pruebas
  Quiero encender, apagar y acelerar un motor
  Para verificar su comportamiento básico

  Escenario: El motor inicia apagado y sin giro
    Dado un motor nuevo
    Entonces el motor debe estar apagado
    Y las RPM deben ser 0

  Escenario: Encender el motor
    Dado un motor nuevo
    Cuando enciendo el motor
    Entonces el motor debe estar encendido
    Y las RPM deben ser 0

  Escenario: Acelerar el motor encendido
    Dado un motor nuevo
    Cuando enciendo el motor
    Y acelero el motor
    Y acelero el motor
    Entonces las RPM deben ser 1000

  Escenario: No se puede acelerar un motor apagado
    Dado un motor nuevo
    Cuando acelero el motor
    Entonces las RPM deben ser 0

  Escenario: Las RPM no superan el máximo
    Dado un motor nuevo
    Cuando enciendo el motor
    Y acelero el motor 10 veces
    Entonces las RPM deben ser 3000

  Escenario: Apagar el motor detiene el giro
    Dado un motor nuevo
    Cuando enciendo el motor
    Y acelero el motor
    Y apago el motor
    Entonces el motor debe estar apagado
    Y las RPM deben ser 0