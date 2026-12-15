import json
from datetime import datetime

with open("mi_json2.json", "r") as _json:
    data = json.load(_json)




# Truco avanzado: meter los datos en un usuario (clase usuario)

class Usuario:
    def __init__(self, usuario = None, contraseña = "", email = "", creacion = "", id = 1, **contexto):
        self.usuario = usuario
        self.contraseña = contraseña
        self.email = email
        self.creacion = creacion
        self.id = id
        self.contexto = contexto
        self._limpiar_campos()

    def _limpiar_campos(self):      # método privado de ahí el _inicial
        for atributo, valor  in self.__dict__.items():
            if not valor: # si es None
                if atributo == "usuario":
                    self.usuario = self.contexto.get("nombre_usuario")

# data tiene mi json serializado!
usuario = Usuario(**data)
print(usuario.__dict__)

