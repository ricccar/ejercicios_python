from abc import ABC, abstractmethod

class AparatoElectrico(ABC):
    def __init__(self):
        self.resistencia = 0
        self.interruptor = False

    def pulsar_interruptor(self):
        print("Click")
        self.interruptor = not self.interruptor

    @abstractmethod
    def funcionalidad(self):
        pass

class Ventilador(AparatoElectrico):
    def funcionalidad(self):
        if self.interruptor:
            print("Se mueven las aspas.")
        else:
            print("Las aspas no se mueven.")

class Bombilla(AparatoElectrico):
    def funcionalidad(self):
        if self.interruptor:
            self.resistencia = 90
            print(f"La bombilla está encendida y su resistencia se encuentra a {self.resistencia} grados.")
        else:
            self.resistencia = 0
            print(f"La bombilla está apagada, la resistencia no calienta.")

class Motor(AparatoElectrico):
    def funcionalidad(self):
        if self.interruptor:
            print(f"El motor está girando.")
        else:
            print(f"El motor está quieto.")


vent = Ventilador()
bomb = Bombilla()
mot = Motor()
vent.funcionalidad()
vent.pulsar_interruptor()
vent.funcionalidad()
vent.pulsar_interruptor()
vent.funcionalidad()
bomb.funcionalidad()
bomb.pulsar_interruptor()
bomb.funcionalidad()
bomb.pulsar_interruptor()
bomb.funcionalidad()
mot.funcionalidad()
mot.pulsar_interruptor()
mot.funcionalidad()
mot.pulsar_interruptor()
mot.funcionalidad()