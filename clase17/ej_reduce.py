
import functools

lista = [1, 2, 3, 4, 5]

def sumar(acumulado, siguiente):
    return acumulado + siguiente

resultado = functools.reduce(sumar, lista)
print(resultado)



lista2 = ["v", "a", "t", "q", "l"]

resultado2 = functools.reduce(lambda char_acc, char_siguiente:  char_acc + char_siguiente, lista2)
print(resultado2)
