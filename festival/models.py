from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q, Sum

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
    fechaCreacion = models.DateField()
    cache = models.DecimalField(max_digits=10, decimal_places=2)
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ['nombre']
        verbose_name = "artista"
        verbose_name_plural = "artistas"
        constraints = [
            models.CheckConstraint(condition=Q(cache__gte=0), name="cacheNoNegativo"),
        ]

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
        constraints = [
            models.CheckConstraint(condition=Q(aforo__gt=0), name="aforoMayor0"),
        ]

    def __str__(self):
        return self.nombre


class Concierto(models.Model):
    nombre = models.CharField(max_length=100)
    fechaHora = models.DateTimeField()
    duracion = models.PositiveIntegerField(help_text="En minutos")
    precio = models.DecimalField(max_digits=6, decimal_places=2)
    descripcion = models.TextField(blank=True, default="")
    escenarios = models.ManyToManyField(Escenario, related_name="conciertos")
    artistas = models.ManyToManyField(Artista, related_name="conciertos")
    entradasDisponibles = models.PositiveIntegerField()
    cancelado = models.BooleanField(default=False)

    class Meta:
        ordering = ['nombre']
        verbose_name = "concierto"
        verbose_name_plural = "conciertos"
        constraints = [
            models.CheckConstraint(condition=Q(duracion__gt=0), name="duracionMayor0"),
            models.CheckConstraint(condition=Q(precio__gte=0), name="precioNoNegativo"),
        ]

    @property
    def aforoTotal(self):
        return self.escenarios.aggregate(t=Sum("aforo"))["t"] or 0

    def clean(self):
        if self.pk and self.entradasDisponibles > self.aforoTotal:
            raise ValidationError("Las entradas disponibles no pueden superar la suma de aforos.")

    def __str__(self):
        return f"{self.nombre} | {self.precio}€ "


class PerfilAsistente(models.Model):
    usuario = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="perfil")
    dni = models.CharField(max_length=9, unique=True)
    telefono = models.CharField(max_length=15)
    fechaNacimiento = models.DateField()
    localidad = models.CharField(max_length=100)

    class Meta:
        ordering = ['usuario__username']
        verbose_name = "perfil de asistente"
        verbose_name_plural = "perfiles de asistentes"

    def __str__(self):
        return self.usuario.username


class Reserva(models.Model):
    class Estado(models.TextChoices):
        CONFIRMADA = "CON", "Confirmada"
        CANCELADA = "CAN", "Cancelada"

    localizador = models.CharField(max_length=12, unique=True)
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="reservas")
    concierto = models.ForeignKey(Concierto, on_delete=models.PROTECT, related_name="reservas")
    fechaReserva = models.DateTimeField(auto_now_add=True)
    numeroEntradas = models.PositiveIntegerField()
    importeTotal = models.DecimalField(max_digits=10, decimal_places=2)
    estado = models.CharField(max_length=3, choices=Estado.choices, default=Estado.CONFIRMADA)

    class Meta:
        ordering = ['localizador']
        verbose_name = "reserva"
        verbose_name_plural = "reservas"
        constraints = [
            models.CheckConstraint(condition=Q(numeroEntradas__gte=1), name="reservaMinUnaEntrada"),
            models.CheckConstraint(condition=Q(importeTotal__gte=0), name="importeNoNegativo"),
        ]

    def __str__(self):
        return self.usuario.username