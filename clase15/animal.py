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


class Delfin(AnimalQueNada):
    def nadar(self):
        print("El delfín está nadando")


class Verdejo(AnimalQueVuela):
    def volar(self):
        print("El verdejo está volando")


class Perro(AnimalQueCorre, AnimalQueNada):
    def correr(self):
        print("El perro está corriendo")

    def nadar(self):
        print("El perro está nadando")


delf = Delfin()
delf.nadar()
verd = Verdejo()
verd.volar()
pat = Pato()
pat.volar()
pat.nadar()
pat.correr()
per = Perro()
per.correr()
per.nadar()
