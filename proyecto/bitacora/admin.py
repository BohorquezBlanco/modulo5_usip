from django.contrib import admin
from .models import Gestor, Diplomado, Modulo, Docente


@admin.register(Gestor)
class GestorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'email')


@admin.register(Diplomado)
class DiplomadoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'gestor')
    list_filter = ('gestor',)


@admin.register(Modulo)
class ModuloAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'diplomado')
    list_filter = ('diplomado',)


@admin.register(Docente)
class DocenteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'especialidad', 'diplomado')
    list_filter = ('diplomado',)