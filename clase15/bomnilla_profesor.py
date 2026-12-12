class InterfazAparatoElectrico:
    def __init__(self):
        self.encendido = False
        
    def encender(self):
        self.encendido = True
        print("El aparato está encendido.")

    def apagar(self):
        self.encendido = False
        print("El aparato está apagado.")

class Bombilla(InterfazAparatoElectrico):
    def __init__(self, intensidad_luminica = 0):
        super().__init__()
        self.intesidad = intensidad_luminica

class Ventilador(InterfazAparatoElectrico):
    def __init__(self, velocidad = 0):
        super().__init__()
        self.velocidad = velocidad

    def modo_turbo(self):
        self.velocidad *= 2

class Circuito:
    def __init__(self, aparato_electrico: InterfazAparatoElectrico):     # Inyección de dependencias
        self.bombilla = aparato_electrico    # Inyección de dependencias
        self.interruptor = False

    def pulsar_interruptor(self):
        self.interruptor = not self.interruptor
        if self.interruptor:
            self.bombilla.encender()
        else:
            self.bombilla.apagar()


circuito = Circuito(Bombilla())
circuito.pulsar_interruptor()
circuito.pulsar_interruptor()
