import itertools

lista = list(range(1,6))

resultado = itertools.accumulate(lista)
print(list(resultado)[-1])
print(list(resultado))

24 noviembre 1:43:45
