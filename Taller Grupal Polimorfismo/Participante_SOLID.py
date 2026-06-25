
# Polimorfismo + Principios SOLID

# Principio S (Responsabilidad Única):
# La clase Participante SOLO se encarga de representar a un participante y su actividad.
# NO genera reportes, NO envia notificaciones, NO persiste datos. Cada una de esas
# responsabilidades vive en su propia clase/interfaz.

class Participante:
    def __init__(self, name, nacionalidad):
        self._name = name          # Atributo protegido
        self._nacionalidad = nacionalidad  # Atributo protegido

    def realizarActividad(self):
        pass
    # Esta funcion tiene un pass ya que sera aplicada con sobreescritura en clases hijas,
    # ya que cada clase tiene una actividad diferente. POLIMORFISMO

    # Principio L (Sustitucion de Liskov):
    # Cualquier clase hija (Jugador, Arbitro, etc.) puede reemplazar a Participante
    # sin romper el programa, porque todas respetan este mismo contrato.
    def descripcion(self):
        return f"Nombre: {self._name}, Nacionalidad: {self._nacionalidad}"
