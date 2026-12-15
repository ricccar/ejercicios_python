from models import MensajeTXT, MensajeJSON
from manager import GestorMensajes

gestor = GestorMensajes()

mensaje_txt = MensajeTXT()
gestor.importar(mensaje_txt, "mensajes.txt")


mensaje_json = MensajeJSON()
gestor.importar(mensaje_json, "mensajes.json")

gestor.exportar(mensaje_json, "mensajes2.json")

gestor.exportar(mensaje_txt, "copia.txt")