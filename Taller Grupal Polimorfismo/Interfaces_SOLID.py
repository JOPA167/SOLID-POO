from abc import ABC, abstractmethod

# Principio I (Segregacion de Interfaces):
# Creamos interfaces ESPECIFICAS y pequeñas. Una clase que solo genera reportes
# no esta obligada a implementar metodos de notificacion ni de persistencia.


# ---- Interfaz Reporte ----
class IReporte(ABC):
    @abstractmethod
    def generar(self, participantes):
        pass


# ---- Interfaz Notificacion ----
class INotificacion(ABC):
    @abstractmethod
    def enviar(self, mensaje):
        pass


# ---- Interfaz Persistencia ----
class IPersistencia(ABC):
    @abstractmethod
    def guardar(self, participantes):
        pass
