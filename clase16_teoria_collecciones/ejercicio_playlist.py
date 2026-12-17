from collections import deque
from pprint import pprint

def playlist(canciones, longitud = 4):
    return deque(canciones, maxlen = longitud)

def añadir_cancion_final(cancion):
    if len(mi_playlist) == mi_playlist.maxlen:
        print("La playlist está llena, se sustituye la última canción")
    mi_playlist.append(cancion)

def añadir_cancion_principio(cancion):
    if len(mi_playlist) == mi_playlist.maxlen:
        print("La playlist está llena, se sustituye la primera canción")
    mi_playlist.appendleft(cancion)
    
mi_playlist = playlist(["La lola", "Camino Soria", "Cien gaviotas", "The river", "My hometown"])

print(mi_playlist)
añadir_cancion_final("Born in the USA")
print(mi_playlist)
añadir_cancion_principio("In the guetto")
print(mi_playlist)