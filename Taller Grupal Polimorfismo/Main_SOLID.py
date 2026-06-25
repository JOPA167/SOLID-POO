from Jugador_SOLID import Jugador
from Arbitro_SOLID import Arbitro
from Medico_SOLID import Medico
from Comentarista_SOLID import Comentarista
from Entrenador_SOLID import Entrenador

from Implementaciones_SOLID import (
    ReportePDF, ReporteExcel,
    Correo, Whatsapp,
    BaseDatos, Archivo,
)
from GestorMundial_SOLID import GestorMundial


# Principio D: aqui (y solo aqui) decidimos QUE implementaciones concretas usar
# y se las "inyectamos" al gestor. Si mañana queremos Excel en vez de PDF,
# o WhatsApp en vez de Correo, solo cambiamos estas lineas.
gestor = GestorMundial(
    reporte=ReportePDF(),      # Cambiar por ReporteExcel() para reporte en Excel
    notificacion=Correo(),     # Cambiar por Whatsapp() para notificar por WhatsApp
    persistencia=BaseDatos(),  # Cambiar por Archivo() para guardar en archivo
)

# Servicio: Registrar participantes
gestor.registrarParticipante(Jugador("Lionel Messi", "Argentina", "Delantero"))
gestor.registrarParticipante(Arbitro("Diego Torres", "Ecuador", "FIFA"))
gestor.registrarParticipante(Medico("Dr. Simi", "Mexico", "Medicina Deportiva"))
gestor.registrarParticipante(Comentarista("Alfonso Laso", "Ecuador", "Teleamazonas"))
gestor.registrarParticipante(Entrenador("Beccace", "Ecuador", "Defensiva"))

# Servicio: Mostrar actividades (polimorfismo)
gestor.mostrarActividades()

# Servicio: Generar reportes
print("\n--- Reporte ---")
gestor.generarReporte()

# Servicio: Enviar notificaciones
print("\n--- Notificacion ---")
gestor.enviarNotificacion("El Mundial ha comenzado!")

# Servicio: Persistir informacion
print("\n--- Persistencia ---")
gestor.persistirInformacion()


# Demostracion del Principio O (Abierto/Cerrado):
# Sin tocar el gestor, creamos otro con Excel + WhatsApp + Archivo.
print("\n========================================")
print(" Mismo gestor, otras implementaciones (Principio O y D)")
print("========================================")
gestor2 = GestorMundial(
    reporte=ReporteExcel(),
    notificacion=Whatsapp(),
    persistencia=Archivo(),
)
gestor2.registrarParticipante(Jugador("Kylian Mbappe", "Francia", "Delantero"))
print("\n--- Reporte ---")
gestor2.generarReporte()
print("\n--- Notificacion ---")
gestor2.enviarNotificacion("Cierre de inscripciones")
print("\n--- Persistencia ---")
gestor2.persistirInformacion()
