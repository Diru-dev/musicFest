from django.utils import timezone
from festival.models import *

cargo = Escenario.objects.create(nombre="Cargo Stage", ubicacion="Contenedores de metal", aforo=5000)
main = Escenario.objects.create(nombre="Main Stage", ubicacion="Cruz gigante", aforo=9000)
fantasm = Artista.objects.create(nombre="Fantasm", pais="Francia", genero=Artista.Genero.INDUSTRIAL, fechaCreacion="2023-07-20", cache=50000, activo=True)
duro = Concierto.objects.create(nombre="Duro Festival", fechaHora=timezone.now(), duracion=660, precio=77, entradasDisponibles=0, cancelado=False)

duro.escenarios.set([cargo, main])
duro.artistas.set([fantasm])
duro.entradasDisponibles = duro.aforoTotal
duro.full_clean()
duro.save()