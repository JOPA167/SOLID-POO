from Participante import *

class Arbitro(Participante):
    def __init__(self, name, nacionalidad, categoria):
        super().__init__(name, nacionalidad)
        self._categoria = categoria #Atributo protegido
        

    def realizarActividad(self):
        print(f"El árbitro de categoría {self._categoria} está dirigiendo un partido.")
        #Override del método realizarActividad() para mostrar la actividad específica del Árbitro.