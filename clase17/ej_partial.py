# Para crear funciones parciales ---> partial de functools
import functools

def descargas_http(usuario, contraseña, url):
    pass

usuario_ana = functools.partial(descargas_http, usuario="ana", contraseña = "123")
usuario_ric = functools.partial(descargas_http, usuario="ric")
descarga_youtube = usuario_ana("www.youtube.com")
descarga_git = usuario_ric("abcd", "www.github.conm")

