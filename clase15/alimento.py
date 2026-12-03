# Alimentos ---> kcal, macros, micros

from abc import ABC, abstractmethod

class Alimento(ABC):
    def __init__(self):
        self.kcal = None
        self.proteinas = None
        self.grasas = None
        self.hidratos = None
        self.otros_nutrientes = {}

    @abstractmethod
    def cocinarse(self):
        pass

class Pan(Alimento):
    def __init__(self, peso: float, tipo: str = "normal"):
        self.kcal = 10.2 * peso
        self.proteinas = 0.01 * peso
        self.grasas = 0.01 * peso
        self.hidratos = 3.4 * peso
        self.otros_nutrientes = {
            "fibra": 0.4 *peso,
            "sal": 0.05 * peso if tipo == "bajo en sal" else 0.15 * peso,
            "semillas": True if tipo == "con semillas" else False
        }

    def cocinarse(self):
        print("Estoy cocinando este pan")

class Pollo(Alimento):
    def __init__(self, peso: float):
        self.kcal = 6.4 * peso
        self.proteinas = 1 * peso
        self.grasas = 0.2 * peso
        self.hidratos = 1.4 * peso
        

    def cocinarse(self):
        print("Estoy cocinando este pollo")

pan = Pan(50, "con semillas")
print(pan.kcal, pan.otros_nutrientes["semillas"])                                        