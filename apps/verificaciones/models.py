from django.db import models
from django.conf import settings


class Verificacion(models.Model):
    """Modelo para el seguimiento de verificaciones y aprobaciones"""
    
    TIPOS_FORMULARIO = [
        ('e14', 'Formulario E-14'),
        ('e24', 'Formulario E-24'),
    ]
    
    RESULTADOS = [
        ('aprobado', 'Aprobado'),
        ('corregido', 'Corregido'),
        ('rechazado', 'Rechazado'),
    ]
    
    # Referencia genérica al formulario
    tipo_formulario = models.CharField(
        max_length=10,
        choices=TIPOS_FORMULARIO,
        verbose_name='Tipo de formulario'
    )
    
    formulario_id = models.PositiveIntegerField(
        verbose_name='ID del formulario'
    )
    
    verificador = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='verificaciones_realizadas',
        verbose_name='Verificador'
    )
    
    resultado = models.CharField(
        max_length=20,
        choices=RESULTADOS,
        verbose_name='Resultado'
    )
    
    observaciones = models.TextField(
        blank=True,
        verbose_name='Observaciones'
    )
    
    fecha_verificacion = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Verificación'
        verbose_name_plural = 'Verificaciones'
        ordering = ['-fecha_verificacion']
        
    def __str__(self):
        return f"Verificación {self.tipo_formulario.upper()} #{self.formulario_id} - {self.get_resultado_display()}"