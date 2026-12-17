from collections import defaultdict
from pprint import pprint
import json

class Empresa:
    def __init__(self, nombre):
        self.nombre = nombre
        self.trabajadores = defaultdict(list)       # clave: categoría, valor: trabajadores (lista)

    def añadir_trabajadores(self, *trabajadores):
        self.trabajadores[categoria].extend(trabajadores)

#    def añadir_varios_trabajadores(self, categoria, lista_trabajadores):
#    def añadir_varios_trabajadores(self, categoria, *lista_trabajadores: tuple[str]):
#        self.trabajadores[categoria].extend(lista_trabajadores)

    def importar_trabajadores(self, ruta_json):
        with open(ruta_json) as mi_json:
            data = json.load(mi_json)       # Lo tengo por categorías

        for categoria, trabajadores in data.items():
            self.trabajadores[categoria].extend(trabajadores)       # Una manera
            # self.añadir_trabajadores(categoria, *trabajadores)       # Otra manera
                        
            

tajamar = Empresa("Tajamar")
"""
tajamar.añadir_trabajadores("HR", "Paula")
tajamar.añadir_trabajadores("HR", "Marta")
tajamar.añadir_trabajadores("Profesorado", "Joaquin")
tajamar.añadir_trabajadores("Limpieza", "Miguel")
tajamar.añadir_trabajadores("Limpieza", "Tomás")
tajamar.añadir_trabajadores("Profesorado", ["Manuel", "Ricardo", "Ana"])
tajamar.añadir_trabajadores("Data", ["Claudia", "Silvia", "Marta"])
"""
#tajamar.importar_trabajadores("Informaticos", "trabajadores.json")
tajamar.importar_trabajadores("trabajadores.json")
print(tajamar.trabajadores)