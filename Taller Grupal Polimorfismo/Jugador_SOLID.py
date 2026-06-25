from Participante_SOLID import *

class Jugador(Participante):
    def __init__(self, name, nacionalidad, posicion):
        super().__init__(name, nacionalidad)
        self._posicion = posicion  # Atributo protegido

    def realizarActividad(self):
        print(f"El jugador de posición {self._posicion} está jugando un partido.")
        # Override del método realizarActividad() para mostrar la actividad específica del jugador.
        # Principio L: Jugador sustituye a Participante respetando el mismo metodo.
