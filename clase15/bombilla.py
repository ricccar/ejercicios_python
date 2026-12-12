from abc import ABC, abstractmethod
 
 
class Encendible(ABC):
    """Interfaz: algo que se puede encender y apagar."""
 
    @abstractmethod
    def encender(self):
        pass
 
    @abstractmethod
    def apagar(self):
        pass
 
 
class Bombilla(Encendible):
    """La bombilla cumple la interfaz Encendible."""
 
    def __init__(self):
        self.encendida = False                 # empieza apagada
 
    def encender(self):
        self.encendida = True
        print("La bombilla se ha encendido")
 
    def apagar(self):
        self.encendida = False
        print("La bombilla se ha apagado")
 
 
class Circuito:
    """Enciende y apaga la bombilla que recibe."""
 
    def __init__(self, bombilla: Encendible):
        """Recibe la bombilla (no la crea él).
 
        Args:
          bombilla: Un objeto que cumpla la interfaz Encendible.
        """
        self.bombilla = bombilla
 
    def encender(self):
        """Enciende la bombilla desde el circuito."""
        self.bombilla.encender()
 
    def apagar(self):
        """Apaga la bombilla desde el circuito."""
        self.bombilla.apagar()
 
 
bombilla = Bombilla()                          # la bombilla se crea FUERA...
circuito = Circuito(bombilla)                  # ...y se le pasa al circuito
 
circuito.encender()
print("¿Encendida?", bombilla.encendida)
circuito.apagar()
print("¿Encendida?", bombilla.encendida)