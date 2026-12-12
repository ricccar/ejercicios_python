from abc import ABC, abstractmethod
from collections.abc import Callable


# Interfaz
class Notificador(ABC):
    @abstractmethod
    def enviar(self, destinatario: str, mensaje: str) -> None:
        pass

# Notificaciones


class NotificadorWhatsApp(Notificador):
    def enviar(self, destinatario: str, mensaje: str) -> None:
        print(f"🟢 [WhatsApp -> {destinatario}]: {mensaje}")


class NotificadorEmail(Notificador):
    def enviar(self, destinatario: str, mensaje: str) -> None:
        print(f"📧 [Email -> {destinatario}]: {mensaje}")


class NotificadorSMS(Notificador):
    def enviar(self, destinatario: str, mensaje: str) -> None:
        print(f"💬 [SMS -> {destinatario}]: {mensaje}")


# Todas reciben un float (importe) y devuelven un bool (éxito o fallo)

def pagar_con_tarjeta(importe: float) -> bool:
    print(f"💳 Procesando pago de {importe:.2f}€ con Tarjeta de Crédito...")
    return True


def pagar_con_bizum(importe: float) -> bool:
    print(f"📲 Enviando solicitud Bizum por {importe:.2f}€...")
    return True


def pagar_sin_saldo(importe: float) -> bool:
    print(f"❌ Error: Saldo insuficiente para pagar {importe:.2f}€.")
    return False

# App Comida


class AppComida:
    def __init__(self, notificador: Notificador):
        self._notificador = notificador

    def cambiar_notificador(self, nuevo_notificador: Notificador) -> None:
        """Permite cambiar el canal de notificación en caliente."""
        self._notificador = nuevo_notificador

    def realizar_pedido(
        self,
        cliente: str,
        plato: str,
        importe: float,
        metodo_pago: Callable[[float], bool]  # <-- Aquí entra el callback
    ) -> None:
        print(f"\n🍔 Nuevo pedido de {cliente}: '{plato}' ({importe:.2f}€)")

        # Paso 1: Ejecutar el callback de pago
        if not metodo_pago(importe):
            mensaje = "🚫 Pedido cancelado: El pago no se pudo completar."
            self._notificador.enviar(cliente, mensaje)
            return

        # Paso 2: Procesar y notificar usando la dependencia inyectada
        mensaje = f"¡Hola {cliente}! Tu pedido '{plato}' ya ha salido hacia tu dirección."
        self._notificador.enviar(cliente, mensaje)


# Pruebas de uso

if __name__ == "__main__":
    # Creamos los notificadores disponibles
    whatsapp = NotificadorWhatsApp()
    email = NotificadorEmail()
    sms = NotificadorSMS()

    # Arrancamos la App usando WhatsApp por defecto
    uber_eats = AppComida(notificador=whatsapp)
    uber_eats.realizar_pedido(
        "Laura", "Pizza Margarita", 14.50, pagar_con_tarjeta)

    # Cambiamos fácilmente a Email para el siguiente pedido
    uber_eats.cambiar_notificador(email)
    uber_eats.realizar_pedido(
        "Carlos", "Sushi Variado", 28.00, pagar_con_bizum)

    # Probamos un pago fallido con SMS (no debería notificar salida)
    uber_eats.cambiar_notificador(sms)
    uber_eats.realizar_pedido(
        "Ana", "Hamburguesa Doble", 12.00, pagar_sin_saldo)
