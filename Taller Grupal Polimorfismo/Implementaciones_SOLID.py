from Interfaces_SOLID import IReporte, INotificacion, IPersistencia

# Principio O (Abierto/Cerrado):
# Podemos AGREGAR nuevos tipos de reporte, notificacion o persistencia creando
# nuevas clases que implementen la interfaz, SIN modificar el codigo del gestor.


# =========================================================
#  Implementaciones de Reporte (Interfaz IReporte)
# =========================================================
class ReportePDF(IReporte):
    def generar(self, participantes):
        print("=== Generando reporte en formato PDF ===")
        for p in participantes:
            print(f"[PDF] {p.descripcion()}")


class ReporteExcel(IReporte):
    def generar(self, participantes):
        print("=== Generando reporte en formato Excel ===")
        for p in participantes:
            print(f"[EXCEL] {p.descripcion()}")


# =========================================================
#  Implementaciones de Notificacion (Interfaz INotificacion)
# =========================================================
class Correo(INotificacion):
    def enviar(self, mensaje):
        print(f"[CORREO] Enviando notificacion por correo: {mensaje}")


class Whatsapp(INotificacion):
    def enviar(self, mensaje):
        print(f"[WHATSAPP] Enviando notificacion por WhatsApp: {mensaje}")


# =========================================================
#  Implementaciones de Persistencia (Interfaz IPersistencia)
# =========================================================
class BaseDatos(IPersistencia):
    def guardar(self, participantes):
        print("[BASE DE DATOS] Guardando participantes en la base de datos...")
        for p in participantes:
            print(f"   -> Insertado en BD: {p.descripcion()}")


class Archivo(IPersistencia):
    def guardar(self, participantes):
        print("[ARCHIVO] Guardando participantes en un archivo...")
        for p in participantes:
            print(f"   -> Escrito en archivo: {p.descripcion()}")
