# Como json pero en binario.
import pickle

var = 10
var2 = {"clave": 1, "otra_clave": ["valor", 100, 0.5]}

# Crea un archivo binario 
with open("test.bin", "wb") as archivo:         # "wb" escritura en binario
    pickle.dump(var2, archivo)

# Leemos el archivo binario
with open("test.bin", "rb") as archivo:
    data = pickle.load(archivo)

print(data)

# Se suele usar para guardar objetos
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

per = Persona("Ricardo", 45)

with open("persona.bin", "wb") as archivo:         # "wb" escritura en binario
    pickle.dump(per, archivo)

with open("persona.bin", "rb") as archivo:
    data = pickle.load(archivo)

print(data.nombre)
print(data.edad)
