from Participante_SOLID import *

class Entrenador(Participante):
    def __init__(self, name, nacionalidad, estrategia):
        super().__init__(name, nacionalidad)
        self._estrategia = estrategia  # Atributo protegido

    def realizarActividad(self):
        print(f"El entrenador de estrategia {self._estrategia} está dirigiendo un entrenamiento.")
        # Override del método realizarActividad() para mostrar la actividad específica del Entrenador.
