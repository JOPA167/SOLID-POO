
#Polimorfismo

class Participante:
    def __init__(self, name, nacionalidad):
        self._name = name #Atributo protegido
        self._nacionalidad = nacionalidad #Atributo protegido
    
    def realizarActividad(self):
        pass
#Esta funcion tiene un pass ya que sera aplicada con sobreescritura en clases hijas, ya que cada clase tiene una actividad diferente.
#POLIMORFISMO