from Participante import *
from Jugador import *
from Arbitro import *
from Medico import *
from Comentarista import *
from Entrenador import *


Participantes =[]
Participantes.append(Jugador("Lionel Messi", "Argentina", "Delantero"))
Participantes.append(Arbitro("Diego Torres", "Ecuador", "FIFA"))
Participantes.append(Medico("Dr. Simi", "Mexico", "Medicina Deportiva"))
Participantes.append(Comentarista("Alfonso Laso", "Ecuador", "Teleamazonas"))
Participantes.append(Entrenador("Beccace", "Ecuador", "Defensiva"))

for participante in Participantes:
    print(f"Nombre: {participante._name}, Nacionalidad: {participante._nacionalidad}") 
    participante.realizarActividad() # Llamamos al método realizarActividad() para cada participante, demostrando el polimorfismo.
    print()
