from django.db import models
from django.core.exceptions import ValidationError
from django.conf import settings
import json


def upload_to_formularios(instance, filename):
    """Función para definir la ruta de subida de imágenes de formularios"""
    return f'formularios/{instance.mesa.puesto.municipio.departamento.codigo}/{instance.mesa.puesto.municipio.codigo}/{instance.mesa.puesto.codigo}/{instance.mesa.numero}/{filename}'


class FormularioE14(models.Model):
    """Modelo para formularios E-14"""
    
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('aprobado', 'Aprobado'),
        ('corregido', 'Corregido'),
        ('rechazado', 'Rechazado'),
    ]
    
    mesa = models.ForeignKey(
        'ubicaciones.Mesa',
        on_delete=models.CASCADE,
        related_name='formularios_e14',
        verbose_name='Mesa'
    )
    
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='formularios_e14_enviados',
        verbose_name='Usuario que envió'
    )
    
    imagen = models.ImageField(
        upload_to=upload_to_formularios,
        verbose_name='Imagen del formulario'
    )
    
    # Datos de votación en formato JSON
    votos_por_partido = models.JSONField(
        default=dict,
        verbose_name='Votos por partido'
    )
    
    total_votantes = models.PositiveIntegerField(
        verbose_name='Total de votantes'
    )
    
    votos_nulos = models.PositiveIntegerField(
        default=0,
        verbose_name='Votos nulos'
    )
    
    votos_no_marcados = models.PositiveIntegerField(
        default=0,
        verbose_name='Votos no marcados'
    )
    
    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='pendiente',
        verbose_name='Estado'
    )
    
    observaciones = models.TextField(
        blank=True,
        verbose_name='Observaciones'
    )
    
    fecha_subida = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Formulario E-14'
        verbose_name_plural = 'Formularios E-14'
        ordering = ['-fecha_subida']
        
    def __str__(self):
        return f"E-14 Mesa {self.mesa.numero} - {self.get_estado_display()}"
    
    def clean(self):
        """Validación personalizada"""
        if self.votos_por_partido:
            total_votos = sum(self.votos_por_partido.values()) + self.votos_nulos + self.votos_no_marcados
            if total_votos > self.total_votantes:
                raise ValidationError('Los votos totales no pueden exceder el total de votantes')
    
    def get_total_votos_validos(self):
        """Calcula el total de votos válidos"""
        if self.votos_por_partido:
            return sum(self.votos_por_partido.values())
        return 0
    
    def get_total_votos(self):
        """Calcula el total de todos los votos"""
        return self.get_total_votos_validos() + self.votos_nulos + self.votos_no_marcados


class FormularioE24(models.Model):
    """Modelo para formularios E-24"""
    
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('aprobado', 'Aprobado'),
        ('corregido', 'Corregido'),
        ('rechazado', 'Rechazado'),
    ]
    
    mesa = models.ForeignKey(
        'ubicaciones.Mesa',
        on_delete=models.CASCADE,
        related_name='formularios_e24',
        verbose_name='Mesa'
    )
    
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='formularios_e24_enviados',
        verbose_name='Usuario que envió'
    )
    
    imagen = models.ImageField(
        upload_to=upload_to_formularios,
        verbose_name='Imagen del formulario'
    )
    
    # Datos de votación en formato JSON
    votos_por_partido = models.JSONField(
        default=dict,
        verbose_name='Votos por partido'
    )
    
    total_votantes = models.PositiveIntegerField(
        verbose_name='Total de votantes'
    )
    
    votos_nulos = models.PositiveIntegerField(
        default=0,
        verbose_name='Votos nulos'
    )
    
    votos_no_marcados = models.PositiveIntegerField(
        default=0,
        verbose_name='Votos no marcados'
    )
    
    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='pendiente',
        verbose_name='Estado'
    )
    
    observaciones = models.TextField(
        blank=True,
        verbose_name='Observaciones'
    )
    
    fecha_subida = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Formulario E-24'
        verbose_name_plural = 'Formularios E-24'
        ordering = ['-fecha_subida']
        
    def __str__(self):
        return f"E-24 Mesa {self.mesa.numero} - {self.get_estado_display()}"
    
    def clean(self):
        """Validación personalizada"""
        if self.votos_por_partido:
            total_votos = sum(self.votos_por_partido.values()) + self.votos_nulos + self.votos_no_marcados
            if total_votos > self.total_votantes:
                raise ValidationError('Los votos totales no pueden exceder el total de votantes')
    
    def get_total_votos_validos(self):
        """Calcula el total de votos válidos"""
        if self.votos_por_partido:
            return sum(self.votos_por_partido.values())
        return 0
    
    def get_total_votos(self):
        """Calcula el total de todos los votos"""
        return self.get_total_votos_validos() + self.votos_nulos + self.votos_no_marcados