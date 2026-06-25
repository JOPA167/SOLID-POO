from Interfaces_SOLID import IReporte, INotificacion, IPersistencia

# Servicio principal: Gestor del Mundial
#
# Principio D (Inversion de Dependencias):
# El gestor depende de las INTERFACES (IReporte, INotificacion, IPersistencia),
# NO de implementaciones concretas (no depende de ReportePDF ni de Correo).
# Asi podemos cambiar el "como" (PDF, Excel, Correo, WhatsApp, BD, Archivo)
# sin tocar el gestor.

class GestorMundial:
    def __init__(self, reporte: IReporte, notificacion: INotificacion, persistencia: IPersistencia):
        self._participantes = []
        self._reporte = reporte            # Depende de la interfaz IReporte
        self._notificacion = notificacion  # Depende de la interfaz INotificacion
        self._persistencia = persistencia  # Depende de la interfaz IPersistencia

    # --- Servicio: Registrar participante ---
    def registrarParticipante(self, participante):
        self._participantes.append(participante)
        print(f"Participante registrado -> {participante.descripcion()}")

    # --- Servicio: Mostrar actividades (POLIMORFISMO) ---
    def mostrarActividades(self):
        print("\n--- Actividades de los participantes ---")
        for participante in self._participantes:
            print(participante.descripcion())
            participante.realizarActividad()  # Polimorfismo
            print()

    # --- Servicio: Generar reportes ---
    def generarReporte(self):
        self._reporte.generar(self._participantes)

    # --- Servicio: Enviar notificaciones ---
    def enviarNotificacion(self, mensaje):
        self._notificacion.enviar(mensaje)

    # --- Servicio: Persistir informacion ---
    def persistirInformacion(self):
        self._persistencia.guardar(self._participantes)
