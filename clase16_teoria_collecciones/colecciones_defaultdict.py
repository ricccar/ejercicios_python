from collections import defaultdict
from pprint import pprint

# setdefault Establece una clave que no existe por defecto.

dicc = {"usuario": "ricardo"}

print(dicc.setdefault("contraseña", "No existe"))
print(dicc["contraseña"])

#---------

s = [("red", 1), ("blue", 2), ("red", 3), ("blue", 4), ("red", 1), ("blue", 4)]
d = defaultdict(set)

for k, v in s:
    d[k].add(v)

print(sorted(d.items()))

#---------
dicc = defaultdict(str)         #None

print(dicc["contraseña"])

# ventaja, puedes trabajar con una clave que no existe

dicc["usuario"] += "Ricardo"
dicc["usuario"] += " Lamelas"

print(dicc)

# Otro ejemplo
alumnos = defaultdict(dict)

alumnos["ana"]["nota_1"] = 10
alumnos["ana"]["nota_2"] = 7
alumnos["miguel"]["nota_1"] = 1
alumnos["juan"]["nota_1"] = 4
alumnos["ana"]["nota_3"] = 8
alumnos["ana"]["nota_1"] = 9
alumnos["miguel"]["nota_5"] = 7.5
alumnos["david"]["nota_1"] = 6
alumnos["ana"]["mal_comportamiento"] = True

print(alumnos)
print(dict(alumnos))
pprint(dict(alumnos))
print(alumnos["ana"].items())