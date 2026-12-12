from abc import ABC, abstractmethod


# 1. INTERFAZ / CONTRATO (Claves para el Reto Extra)
# Cualquier sistema actual o futuro debe heredar de aquí.
class SistemaMision(ABC):
    def __init__(self, nombre: str):
        self.nombre = nombre

    @abstractmethod
    def verificar_alerta(self) -> str | None:
        """Evalúa el estado del sistema y devuelve un mensaje de alerta si hay peligro."""
        pass

    def activar(self):
        pass

    def desactivar(self):
        pass

# 2. IMPLEMENTACIONES DE LOS SUBSISTEMAS


class SensorOxigeno(SistemaMision):
    def __init__(self, nivel_actual: float, umbral_peligro: float = 19.5):
        super().__init__("Sensor de Oxígeno v1")
        self.nivel_actual = nivel_actual  # Porcentaje (%)
        self.umbral_peligro = umbral_peligro

    def verificar_alerta(self) -> str | None:
        if self.nivel_actual < self.umbral_peligro:
            return f"🚨 ALERTA CRÍTICA [{self.nombre}]: Oxígeno bajo ({self.nivel_actual}%)."
        return None


class GeneradorElectrico(SistemaMision):
    def __init__(self, bateria: float = 50.0):
        super().__init__("Generador Solar/Nuclear")
        self.bateria = bateria

    def cargar(self, cantidad: float):
        self.bateria = min(100.0, self.bateria + cantidad)

    def descargar(self, cantidad: float):
        self.bateria = max(0.0, self.bateria - cantidad)

    def verificar_alerta(self) -> str | None:
        if self.bateria < 5.0:
            return f"🔋 ALERTA ENERGÍA [{self.nombre}]: Batería crítica al {self.bateria}%."
        return None


class SistemaComunicaciones(SistemaMision):
    def __init__(self, conectado: bool = False):
        super().__init__("Antena Deep-Space")
        self.conectado = conectado

    def establecer_conexion(self):
        self.conectado = True

    def cortar_conexion(self):
        self.conectado = False

    def verificar_alerta(self) -> str | None:
        if not self.conectado:
            return f"📡 ALERTA COMUNICACIONES [{self.nombre}]: Enlace con la Tierra perdido."
        return None

    def activar(self):
        self.establecer_conexion()

    def desactivar(self):
        self.cortar_conexion()

# Sistema creativo extra


class EscudoRadiacionSolar(SistemaMision):
    def __init__(self, radiacion_msv: float):
        super().__init__("Escudo Magnetosférico")
        self.radiacion_msv = radiacion_msv

    def verificar_alerta(self) -> str | None:
        if self.radiacion_msv > 50.0:
            return f"☢️ ALERTA RADIACIÓN [{self.nombre}]: Tormenta solar detectada ({self.radiacion_msv} mSv)."
        return None


# 3. RETO EXTRA: Evolución de un sistema dentro de 1 año
# Funciona distinto por dentro (usa presión en kPa en lugar de %), pero respeta el contrato.
class SensorOxigenoCuanticoV2(SistemaMision):
    def __init__(self, presion_kpa: float):
        super().__init__("Sensor Cuántico O2 v2 (2027)")
        self.presion_kpa = presion_kpa

    def verificar_alerta(self) -> str | None:
        if self.presion_kpa < 18.0:
            return f"🚨 ALERTA V2 [{self.nombre}]: Presión parcial de O2 insuficiente ({self.presion_kpa} kPa)."
        return None


# 4. CENTRO DE CONTROL (Recibe las dependencias inyectadas)
class CentroDeControl:
    MAX_SISTEMAS = 2

    def __init__(self, sistemas_iniciales: list[SistemaMision] | None = None):
        self._sistemas_conectados: list[SistemaMision] = []
        if sistemas_iniciales:
            for sistema in sistemas_iniciales:
                self.conectar_sistema(sistema)

    def conectar_sistema(self, sistema: SistemaMision):
        if len(self._sistemas_conectados) >= self.MAX_SISTEMAS:
            raise RuntimeError(
                f"❌ Error de capacidad: No se puede conectar '{sistema.nombre}'. "
                f"Máximo {self.MAX_SISTEMAS} sistemas activos."
            )
        sistema.activar()
        self._sistemas_conectados.append(sistema)
        print(f"✅ Conectado: {sistema.nombre}")

    def desconectar_sistema(self, sistema: SistemaMision):
        if sistema in self._sistemas_conectados:
            sistema.desactivar()
            self._sistemas_conectados.remove(sistema)
            print(f"🔌 Desconectado: {sistema.nombre}")

    def monitorear_mision(self):
        print("\n--- 🛰️ REPORTE DEL CENTRO DE CONTROL ---")
        if not self._sistemas_conectados:
            print("No hay sistemas conectados.")
            return

        alertas_activas = False
        for sistema in self._sistemas_conectados:
            alerta = sistema.verificar_alerta()
            if alerta:
                print(alerta)
                alertas_activas = True
            else:
                print(f"🟢 {sistema.nombre}: Operando normalmente.")

        if not alertas_activas:
            print("✨ Todos los sistemas conectados están seguros.")


# ==========================================
# SIMULACIÓN DE LA MISIÓN A MARTE
# ==========================================
if __name__ == "__main__":
    # Instanciamos los dispositivos por separado
    oxigeno = SensorOxigeno(nivel_actual=20.9)
    generador = GeneradorElectrico(bateria=12.0)
    comunicaciones = SistemaComunicaciones(conectado=False)
    escudo = EscudoRadiacionSolar(radiacion_msv=75.0)

    # Inyectamos 2 sistemas al Centro de Control
    houston = CentroDeControl(sistemas_iniciales=[oxigeno, generador])
    houston.monitorear_mision()

    # Intentamos conectar un 3er sistema (falla por restricción de la misión)
    try:
        houston.conectar_sistema(comunicaciones)
    except RuntimeError as e:
        print(f"\n{e}")

    # Simulamos desgaste de batería y caída de oxígeno
    generador.descargar(9.0)  # Baja al 3% (< 5%)
    oxigeno.nivel_actual = 17.0  # Nivel peligroso
    houston.monitorear_mision()

    # Cambiamos de sistemas conectados (desconectamos generador, conectamos comunicaciones)
    print("\n--- 🔄 RECONFIGURANDO HARDWARE ---")
    houston.desconectar_sistema(generador)
    houston.conectar_sistema(comunicaciones)
    houston.monitorear_mision()

    # RETO EXTRA: Ha pasado 1 año y actualizamos el sensor de oxígeno
    # El Centro de Control NO sufre modificaciones en su código.
    print("\n--- 🚀 ACTUALIZACIÓN DE MISIÓN (1 AÑO DESPUÉS) ---")
    oxigeno_v2 = SensorOxigenoCuanticoV2(presion_kpa=15.2)
    houston.desconectar_sistema(oxigeno)
    houston.conectar_sistema(oxigeno_v2)
    houston.monitorear_mision()

    comunicaciones.cortar_conexion()
    houston.monitorear_mision()
