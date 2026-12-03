from abc import ABC, abstractmethod

class AnimalQueCorre(ABC):
    @abstractmethod
    def correr(self):
        pass

class AnimalQueNada(ABC):
    @abstractmethod
    def nadar(self):
        pass

class AnimalQueVuela(ABC):
    @abstractmethod
    def volar(self):
        pass

class Pato(AnimalQueCorre, AnimalQueNada, AnimalQueVuela):
    def correr(self):
        print("El pato está corriendo")

    def nadar(self):
        print("El pato está nadando")

    def volar(self):
        print("El pato está volando")