from django.db import models
from django.conf import settings
from django.db.models import Q, Max, Min, Avg, Count, ProtectedError
from datetime import datetime
from django.conf import timezone

# Create your models here.
class Artista(models.Model):
    class Genero(models.TextChoices):
        POP = "POP", "Pop"
        ROCK = "RCK", "Rock"
        TECHNO = "TEC", "Techno"
        OTRO = "OTR", "Otro"

    nombre = models.CharField(max_length=100, unique=True)
    pais = models.CharField(max_length=100)
    genero = models.CharField(max_length=3, choices=Genero.choices, default=Genero.OTRO)
    fechaCreacion = models.DateField(auto_now_add=True)
    cache = models.PositiveIntegerField()
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ['nombre']
        verbose_name = "artista"
        verbose_name_plural = "artistas"

    def __str__(self):
        return self.nombre