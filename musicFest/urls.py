from django.contrib import admin
from django.urls import path
from festival import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cargarDatos/', views.cargarDatos, name="cargarDatos"),
]
