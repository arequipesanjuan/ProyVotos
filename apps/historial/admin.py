from django.contrib import admin
from .models import HistorialCambio


@admin.register(HistorialCambio)
class HistorialCambioAdmin(admin.ModelAdmin):
    list_display = ('modelo', 'objeto_id', 'accion', 'usuario', 'fecha_cambio')
    list_filter = ('accion', 'modelo', 'fecha_cambio')
    search_fields = ('modelo', 'usuario__username')
    readonly_fields = ('hash_integridad', 'fecha_cambio')
    
    def has_add_permission(self, request):
        return False
    
    def has_change_permission(self, request, obj=None):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return False