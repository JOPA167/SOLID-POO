from Participante_SOLID import *

class Comentarista(Participante):
    def __init__(self, name, nacionalidad, canal):
        super().__init__(name, nacionalidad)
        self._canal = canal  # Atributo protegido

    def realizarActividad(self):
        print(f"El comentarista del canal {self._canal} está transmitiendo un partido.")
        # Override del método realizarActividad() para mostrar la actividad específica del Comentarista.
