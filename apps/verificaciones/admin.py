from django.contrib import admin
from .models import Verificacion


@admin.register(Verificacion)
class VerificacionAdmin(admin.ModelAdmin):
    list_display = ('tipo_formulario', 'formulario_id', 'verificador', 'resultado', 'fecha_verificacion')
    list_filter = ('tipo_formulario', 'resultado', 'fecha_verificacion')
    search_fields = ('verificador__username', 'observaciones')
    readonly_fields = ('fecha_verificacion',)