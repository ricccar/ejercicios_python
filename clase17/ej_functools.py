import functools
import time

@functools.cache            # Sirve para guardar en memoria las operaciones realizadas, input y output
def factorial(n):
    return n * factorial(n-1) if n else 1    

antes = time.time()
resultado = factorial(20)
ahora = time.time()
print(resultado)
print(f"En tiempo: {ahora - antes}")

# Sirve para guardar en memoria las operaciones realizadas, input y output
# Si se quita los cálculos iguales se tienen que seguir realizando
@functools.cache            
def elevar_extremo(n):
    return n ** n    

antes = time.time()
resultado = elevar_extremo(1000000)
resultado = elevar_extremo(1000000)
resultado = elevar_extremo(1000000)
resultado = elevar_extremo(1000000)
ahora = time.time()
#print(resultado)
print(f"En tiempo: {ahora - antes}")