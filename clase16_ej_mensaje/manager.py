from interfaces import IMensaje

class GestorMensajes:
    def importar(self, mensaje:IMensaje, ruta: str):
        mensaje.importar(ruta)

    def exportar(self, mensaje: IMensaje, ruta: str):
        mensaje.exportar(ruta)
        