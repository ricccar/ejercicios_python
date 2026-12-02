# Diseño de software

# Principios SOLID

# 1 - Single responsability (responsabilidad unica)

class ErrorConexion(Exception):
    pass


class Conexion:
    def __init__(self, ruta: str, puerto: int, usuario: str, contraseña: str, validadores: dict[function] = {}, *, contexto: dict = {}):
        self.ruta = ruta
        self.puerto = puerto
        self.uri = f"{ruta}:{puerto}"
        self.usuario = usuario
        self.contraseña = contraseña
        self.validadores = validadores
        self.contexto = contexto

    def get_uri(self):
        return self.uri

    def validar_usuario(self):
        if self.validadores:
            validador = self.validadores.get("validar_usuario")
            resultado = validador(self.usuario)
            return resultado

    def validar_contraseña(self):
        if self.validadores:
            validador = self.validadores.get("validar_contraseña")
            resultado = validador(self.contraseña)
            return resultado

    def validar(self):
        resultados = []
        for validador, validador_funcion in self.validadores.items():
            if validador == "validar_usuario":
                resultados.append(validador_funcion(self.usuario))
            elif validador == "validar_contraseña":
                resultados.append(validador_funcion(self.contraseña))
            resultados.append(validador_funcion(self.contexto))
        return resultados

    def conectar_base_datos(self):
        try:
            exito_validar = self.validar()
            if False in exito_validar:
                raise ErrorConexion("La conexion a base de datos ha fallado")
            print("Se ha conectado a base de datos")
            ...
        except Exception as error:
            print(f"Error: {repr(error)}")
            return None
