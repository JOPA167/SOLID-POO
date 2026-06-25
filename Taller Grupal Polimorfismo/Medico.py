from Participante import *
class Medico(Participante):
    def __init__(self, name, nacionalidad,  especialidad):
        super().__init__(name, nacionalidad)
        self._especialidad = especialidad#Atributo protegido
    
    def realizarActividad(self):
        print(f"El médico de especialidad:{self._especialidad} está atendiendo a un jugador lesionado.")
        #Override del método realizarActividad() para mostrar la actividad específica del Medico.