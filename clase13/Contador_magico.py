class Contador:
    def __iter__(self):
        return self

    def __init__(self, numero_inicio, numero_final):
        self.n_contador = numero_inicio
        self.n.final = numero_final

    def __next__(self):
