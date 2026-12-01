class Contador:
    def __iter__(self):
        return self

    def __init__(self, numero_inicio = 0, numero_final = 1, salto = 1):
        self.n_contador = numero_inicio
        self.n_final = numero_final
        self.salto = salto

    def __next__(self):
        if self.n_contador < self.n_final:
            self.n_contador += self.salto
            return self.n_contador
        else:
            raise StopIteration

for numero in Contador(1,50,3):
    print (numero)
