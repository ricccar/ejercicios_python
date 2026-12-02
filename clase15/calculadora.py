import math

# 2 O ---> Open/close, para ampliar el codigo crearemos otra clase calculadora que herede de calculadora

class Calculadora:
    def __init__(self):
        pass

    def sumar(self, n1: float, n2: float) -> float:
        return n1 + n2

    def restar(self, n1: float, n2: float) -> float:
        return n1 - n2

    def multiplicar(self, n1: float, n2: float) -> float:
        return n1 * n2

    def dividir(self, n1: float, n2: float) -> float:
        if n2 == 0:
            raise ZeroDivisionError("El denominador no puede ser cero")
        else:
            return n1 / n2

class ClaculadoraExtendida(Calculadora):
    def elevar_cuadrado(self, n1: float) -> float:
        return n1 ** 2

    def raiz_cuadrada(self, n1: float) -> float:
        if n1 < 0:
            raise ValueError("No existe la raiz cuadrada de un número negativo")
        else:
            return n1 ** (1/2)



calc = Calculadora()
calc2 = ClaculadoraExtendida()
print(calc.sumar(4,5))
print(calc.restar(4,5))
print(calc.multiplicar(4,5))
print(calc.dividir(4,2))
print(calc2.elevar_cuadrado(4))
print(calc2.raiz_cuadrada(-4))


# 3 L ---> Liskov substitution (sustitución de Liskov) Las clases hijas deben ser representadas por las clases padres.

# No representa el padre a la clase hija

class Avion:
    def volar(self):
        print("Estoy volando")

class Gorrion(Avion):
    pass


# 4 I ---> Interface segregation (segregación de interfaces)

