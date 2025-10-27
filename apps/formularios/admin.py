from django.contrib import admin
from .models import FormularioE14, FormularioE24


@admin.register(FormularioE14)
class FormularioE14Admin(admin.ModelAdmin):
    list_display = ('mesa', 'usuario', 'estado', 'total_votantes', 'fecha_subida')
    list_filter = ('estado', 'mesa__puesto__municipio__departamento', 'fecha_subida')
    search_fields = ('mesa__numero', 'usuario__username')
    readonly_fields = ('fecha_subida', 'fecha_actualizacion')


@admin.register(FormularioE24)
class FormularioE24Admin(admin.ModelAdmin):
    list_display = ('mesa', 'usuario', 'estado', 'total_votantes', 'fecha_subida')
    list_filter = ('estado', 'mesa__puesto__municipio__departamento', 'fecha_subida')
    search_fields = ('mesa__numero', 'usuario__username')
    readonly_fields = ('fecha_subida', 'fecha_actualizacion')