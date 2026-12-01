from django.shortcuts import render
from datetime import date
from django.contrib.auth import get_user_model
from django.db import transaction
from django.db.models import Sum
from django.utils import timezone
from festival.models import Artista, Concierto, Escenario, Reserva, PerfilAsistente

# Create your views here.
def cargarDatos(request):
    pass
    return render(request, "festival/cargarDatos.html")