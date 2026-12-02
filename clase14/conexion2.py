# Diseño de software

# Principios SOLID

# 1 - Single responsability (responsabilidad unica)

class ErrorConexion(Exception):
    pass


def validar(uri: str, contexto: dict = {}, funciones=tuple[function]):
    contexto["uri"] = uri
    return [funcion(**contexto) for funcion in funciones]


class Conexion:
    def __init__(self, ruta: str, puerto: int, *, contexto: dict = {}):
        self.ruta = ruta
        self.puerto = puerto
        self.contexto = contexto

    def get_uri(self):
        return f"{self.ruta}:{self.puerto}"

    def conectar_base_datos(self):
        try:
            validaciones = validar(self.get_uri(), self.contexto)
            if False in validaciones:
                raise ErrorConexion("La conexion a base de datos ha fallado")
            print("Se ha conectado a base de datos")
            ...
        except Exception as error:
            print(f"Error: {repr(error)}")
            return None
