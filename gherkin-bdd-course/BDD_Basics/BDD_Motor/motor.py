class Motor:
    RPM_MAXIMAS = 3000
    PASO_RPM = 500

    def __init__(self):
        self.encendido = False
        self.rpm = 0

    def encender(self):
        self.encendido = True

    def apagar(self):
        self.encendido = False
        self.rpm = 0

    def acelerar(self):
        # A motor that is off cannot accelerate
        if self.encendido:
            self.rpm = min(self.rpm + self.PASO_RPM, self.RPM_MAXIMAS)