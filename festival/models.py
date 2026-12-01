from django.db import models
from django.conf import settings
from django.db.models import Q, Max, Min, Avg, Count, ProtectedError
from datetime import datetime
from django.conf import timezone

# Create your models here.
class Artista(models.Model):
    class Genero(models.TextChoices):
        INDUSTRIAL = "IND", "Industrial"
        HARDTECHNO = "HTC", "Hardtechno"
        SCHRANZ = "SCH", "Schranz"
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


class Escenario(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    ubicacion = models.CharField(max_length=150)
    aforo = models.PositiveIntegerField()
    cubierto = models.BooleanField(default=False)

    class Meta:
        ordering = ['nombre']
        verbose_name = "escenario"
        verbose_name_plural = "escenarios"

    def __str__(self):
        return self.nombre


class Concierto(models.Model):
    nombre = models.CharField(max_length=100)
    fechaHora = models.DateTimeField(auto_now_add=True)
    duracion = models.PositiveIntegerField()
    precio = models.DecimalField(max_digits=6, decimal_places=2)
    escenario = models.ManyToManyField(Escenario, related_name="conciertos")
    artistas = models.ManyToManyField(Artista, related_name="conciertos")
    entradasDisponibles = models.PositiveIntegerField()
    cancelado = models.BooleanField(default=False)

    class Meta:
        ordering = ['nombre']
        verbose_name = "concierto"
        verbose_name_plural = "conciertos"

    def __str__(self):
        return f"{self.nombre} | {self.precio}€ "


class PerfilAsistente(models.Model):
    usuario = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="perfil")
    dni = models.CharField(max_length=9, unique=True)
    telefono = models.CharField(max_length=15)
    fechaNacimiento = models.DateTimeField()
    localidad = models.CharField(max_length=100)

    class Meta:
        ordering = ['usuario__username']
        verbose_name = "usuario"
        verbose_name_plural = "usuarios"

    def __str__(self):
        return self.usuario.username


class Reserva(models.Model):
    