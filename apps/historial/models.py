from django.db import models
from django.conf import settings
import hashlib
import json


class HistorialCambio(models.Model):
    """Modelo para el seguimiento de cambios del sistema"""
    
    ACCIONES = [
        ('create', 'Crear'),
        ('update', 'Actualizar'),
        ('delete', 'Eliminar'),
    ]
    
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='cambios_realizados',
        verbose_name='Usuario'
    )
    
    modelo = models.CharField(
        max_length=100,
        verbose_name='Modelo afectado'
    )
    
    objeto_id = models.PositiveIntegerField(
        verbose_name='ID del objeto'
    )
    
    accion = models.CharField(
        max_length=20,
        choices=ACCIONES,
        verbose_name='Acción'
    )
    
    estado_anterior = models.JSONField(
        null=True,
        blank=True,
        verbose_name='Estado anterior'
    )
    
    estado_nuevo = models.JSONField(
        null=True,
        blank=True,
        verbose_name='Estado nuevo'
    )
    
    hash_integridad = models.CharField(
        max_length=64,
        verbose_name='Hash de integridad'
    )
    
    fecha_cambio = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Historial de Cambio'
        verbose_name_plural = 'Historial de Cambios'
        ordering = ['-fecha_cambio']
        
    def __str__(self):
        return f"{self.get_accion_display()} {self.modelo} #{self.objeto_id} por {self.usuario.username}"
    
    def save(self, *args, **kwargs):
        """Genera hash de integridad antes de guardar"""
        if not self.hash_integridad:
            data = {
                'usuario_id': self.usuario.id,
                'modelo': self.modelo,
                'objeto_id': self.objeto_id,
                'accion': self.accion,
                'estado_anterior': self.estado_anterior,
                'estado_nuevo': self.estado_nuevo,
            }
            self.hash_integridad = hashlib.sha256(
                json.dumps(data, sort_keys=True).encode()
            ).hexdigest()
        super().save(*args, **kwargs)