class Puerta:
    def __init__(self):
        self.abierta = False
        self.bloqueada = False
        self.ultimo_intento_fallido = False

    def abrir(self):
        if self.bloqueada:
            self.ultimo_intento_fallido = True
        else:
            self.abierta = True
            self.ultimo_intento_fallido = False

    def cerrar(self):
        self.abierta = False

    def bloquear(self):
        # Only a closed door can be locked
        if not self.abierta:
            self.bloqueada = True

    def desbloquear(self):
        self.bloqueada = False