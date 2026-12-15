from interfaces import IMensaje
import json


class MensajeTXT(IMensaje):
    def __init__(self, mensaje: str = ""):
        self.mensaje = mensaje

    def importar(self, ruta: str):
        with open(ruta, "r") as archivo:
            self.mensaje = archivo.read()

    def exportar(self, ruta: str):
        with open(ruta, "w") as archivo:
            archivo.write(self.mensaje)

class MensajeJSON(IMensaje):
    def __init__(self, mensaje: str = ""):
        self.mensaje = mensaje

    def importar(self, ruta: str):
        with open(ruta, "r") as archivo:
            self.mensaje = json.load(archivo)

    def exportar(self, ruta: str):
        with open(ruta, "w") as archivo:
            json.dump(
                self.mensaje,
                archivo,
                indent = 4
                )
         

