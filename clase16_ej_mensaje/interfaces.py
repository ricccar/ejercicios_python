"""
Ejercicio:
Hacer un gestor de mensajes, que pueda manejar mensajes (tanto enviar como recibir), por otra parte, tenemos que tener mensajes que se puedan gestionar como txt, y mensajes que se puedan gestionar como json
Lo que el usuario tendrá es o bien un json o txt, y tendremos que conseguir que eso sea un mensaje, y que la info este en un objeto
O bien al contrario, un mensaje de uno de esos dos tipos, y que se convierta en un json o txt
Todo a través del gestor!
Puntos extra si dividimos un poco el código en varios módulos!
Por cierto, el código debería de poder adaptar fácilmente otro tipo de mensajes (SMS, email, HTML, etc...)
"""

from abc import ABC, abstractmethod

class IMensaje(ABC):

    @abstractmethod
    def __init__(self, mensaje: str):
        self.mensaje = mensaje

    @abstractmethod
    def importar(self, ruta: str):
        pass
    
    @abstractmethod
    def exportar(self, ruta: str):
        pass
    
            