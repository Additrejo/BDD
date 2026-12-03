# language: es
Característica: Puerta con cerradura
  Como usuario
  Quiero abrir, cerrar y bloquear una puerta
  Para controlar el acceso a una habitación

  Escenario: La puerta inicia cerrada y sin bloqueo
    Dado una puerta nueva
    Entonces la puerta debe estar cerrada
    Y la puerta no debe estar bloqueada

  Escenario: Abrir una puerta cerrada
    Dado una puerta nueva
    Cuando abro la puerta
    Entonces la puerta debe estar abierta

  Escenario: Cerrar una puerta abierta
    Dado una puerta nueva
    Cuando abro la puerta
    Y cierro la puerta
    Entonces la puerta debe estar cerrada

  Escenario: No se puede abrir una puerta bloqueada
    Dado una puerta nueva
    Cuando bloqueo la puerta
    Y abro la puerta
    Entonces la puerta debe estar cerrada
    Y el intento de apertura debe ser rechazado

  Escenario: Abrir la puerta después de desbloquearla
    Dado una puerta nueva
    Cuando bloqueo la puerta
    Y desbloqueo la puerta
    Y abro la puerta
    Entonces la puerta debe estar abierta

  Escenario: No se puede bloquear una puerta abierta
    Dado una puerta nueva
    Cuando abro la puerta
    Y bloqueo la puerta
    Entonces la puerta no debe estar bloqueada