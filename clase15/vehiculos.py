
import abc          # abstract base class

class Vehiculo(abc.ABC):        # ABC = interfaz
    def __init__(self, pasajeros, combustible):
        self.pasajeros = pasajeros
        self.combustible = combustible
        self.velocidad = None  # hay que sobreescribir

    @abc.abstractmethod     # Cuando cree una clase hija debe tener este método implementado, si no dará error.
    def moverse(self):      # Método guía (sobreescrito)
        pass

class Tren(Vehiculo):
    def __init__(self, pasajeros, combustible):
        super().__init__(pasajeros, combustible)
        self.velocidad = 300
        self.medio_trasporte = "vías ferroviarias"

    def moverse(self):     
        print("El tren se está moviendo")

class Taxi(Vehiculo):
    def __init__(self, pasajeros, combustible, precio):
        super().__init__(pasajeros, combustible)
        self.velocidad = 120
        self.medio_trasporte = "carretera"
        self.precio = precio

    def moverse(self):
        print("El taxi se está moviendo")

    def recoger_clientes(self, cliente: Persona):
        print("Se ha recogido a {cliente.nombre}")

class Avion(Vehiculo):
    def __init__(self, pasajeros, combustible, origen, destino):
        super().__init__(pasajeros, combustible)
        self.velocidad = 1200
        self.medio_trasporte = "aire"
        self.origen = origen
        self.destino = destino

    def moverse(self):
        print("El avión está volando")

    def despegar(self):
        print("Se avión despega desde {self.origen}")

    def aterrizar(self):
        print("Se avión ateriza en {self.destino}")
