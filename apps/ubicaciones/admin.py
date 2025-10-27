from django.contrib import admin
from .models import Departamento, Municipio, Puesto, Mesa


@admin.register(Departamento)
class DepartamentoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'created_at')
    search_fields = ('codigo', 'nombre')
    ordering = ('nombre',)


@admin.register(Municipio)
class MunicipioAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'departamento', 'created_at')
    list_filter = ('departamento',)
    search_fields = ('codigo', 'nombre', 'departamento__nombre')
    ordering = ('departamento__nombre', 'nombre')


@admin.register(Puesto)
class PuestoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'municipio', 'created_at')
    list_filter = ('municipio__departamento', 'municipio')
    search_fields = ('codigo', 'nombre', 'municipio__nombre')
    ordering = ('municipio__nombre', 'nombre')


@admin.register(Mesa)
class MesaAdmin(admin.ModelAdmin):
    list_display = ('numero', 'puesto', 'total_votantes', 'created_at')
    list_filter = ('puesto__municipio__departamento', 'puesto__municipio', 'puesto')
    search_fields = ('numero', 'puesto__nombre')
    ordering = ('puesto__nombre', 'numero')