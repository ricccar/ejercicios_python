class It_Libro:
    def __init__(self, n_paginas):
        self.n_paginas = n_paginas
        self.contador = 0

    def __next__(self):
        if self.contador < self.n_paginas:
            self.contador += 20
            return self.contador
        else:
            raise StopIteration()

class Libro:        # Iterable
    def __init__(self, autor, titulo, n_paginas):
        self.autor = autor
        self.titulo = titulo
        self.n_paginas = n_paginas

    def __iter__(self):
        return It_Libro(self.n_paginas)

libro = Libro("Unamuno", "El viaje a ninguna parte", 425)
for pagina in libro:
    print(pagina)