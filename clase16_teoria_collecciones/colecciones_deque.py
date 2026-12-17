from collections import deque
from pprint import pprint
import json

mi_lista = deque([1, 2, 3, 4, 5, 6])       # Cola con dos accesos, inicial y final. Rápida para los accesos a los extremos
mi_lista.pop()          # Elimina el último
mi_lista.popleft()      # Elimina el primero
mi_lista.append(15)     # Agrega al final
mi_lista.appendleft(21)     # Agrega al inicio
mi_lista.rotate()       # les mueve, de sitio, por defecto 1 posisión
mi_lista.rotate(3)       # les mueve 3 posiciones


print(mi_lista)

mi_lista2 = deque([10, 20, 30, 40, 50, 60, 70, 80], maxlen = 9)   # Lista con un máximo de 9 elementos
mi_lista2.extend([4, 5, 6])      # Si excedo el máximo se irán colocando al final, y se moverá como una cola, los primeros elementos irán saliendo.

print(mi_lista2)
