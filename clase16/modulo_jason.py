# Serializar

# OBJETO -----> Texto
# dumps()

# Deserializar

# Texto -----> OBJETO
# loads()


import json
from datetime import datetime

diccionario = {
    "usuario": "ricardo",
    "contraseña": "abc123",
    "email": "ricardo@test.com",
    "creacion": str(datetime.now()),
    "id": 12345678
}

serializado = json.dumps(diccionario)
print(serializado, type(serializado))

deserializado = json.loads(serializado)
print(deserializado, type(deserializado))


# Lo trataremos como un archivo:

diccionario = {
    "usuario": "ricardo",
    "contraseña": "abc123",
    "email": "ricardo@test.com",
    "creacion": str(datetime.now()),
    "id": 12345678
}

# with open("mi_json.json", "w") as mi_archivo:
#    json.dump(diccionario, mi_archivo)

with open("mi_json.json", "r") as _json:
    data = json.load(_json)

print(data)


# Truco avanzado: meter los datos en un usuario (clase usuario)

class Usuario:
    def __init__(self, usuario, contraseña, email, creacion, id):
        self.usuario = usuario
        self.contraseña = contraseña
        self.email = email
        self.creacion = creacion
        self.id = id


# data tiene mi json serializado!
usuario = Usuario(**data)
print(usuario.usuario)
print(usuario.id)
print(usuario.email)
print(usuario.contraseña)


# No funciona si el nombre de las claves difiere de los nombres recibidos aunque se puede solucionar
"""
class Usuario2:
    def __init__(self, usuario=None, contrasena="", email="", creacion="", id=1, **contexto):
        self.usuario = usuario
        self.contrasena = contrasena
        self.email = email
        self.creacion = creacion
        self.id = id
        self.contexto = contexto
        self._limpiar_campos()

    def _limpiar_campos(self):
        for atributo, valor in self.__dict__.items():
            if not valor:   # Si no es None
                if atributo == "usuario":
                    self.usuario = self.contexto.get("nombre_usuario")

    usuario2 = Usuario2(**data)
    print(usuario2.__dict__)
"""
