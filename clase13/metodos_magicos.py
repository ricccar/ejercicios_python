class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def __str__(self):              # Imprime por pantalla
        return f"{self.nombre}, de {self.edad} años de edad"

    def __eq__(self, other):        # Definir comparación entre objetos de la misma clase
        return True if self.nombre == other.nombre and self.edad == other.edad else False

    def __gt__(self, other):        # greather than, mayor que, funciona también con el menor que
        return True if self.edad > other.edad else False

    def __len__(self):              # define la longitud
        return self.edad


rik = Persona("Ricardo", 50)
rik2 = Persona("Ricardo", 47)
print(rik)
print(rik == rik2)
print(rik > rik2)
print(len(rik))
