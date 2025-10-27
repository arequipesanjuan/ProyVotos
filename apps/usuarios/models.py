from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):
    """
    Modelo de usuario personalizado que extiende AbstractUser
    con campos específicos para roles y asignación geográfica.
    """
    
    ROLES = [
        ('testigo', 'Testigo Electoral'),
        ('coordinador_puesto', 'Coordinador de Puesto'),
        ('coordinador_municipal', 'Coordinador Municipal'),
        ('coordinador_departamental', 'Coordinador Departamental'),
        ('auditor', 'Auditor'),
        ('sistemas', 'Área de Sistemas'),
    ]
    
    rol = models.CharField(
        max_length=30,
        choices=ROLES,
        verbose_name='Rol'
    )
    
    # Asignación geográfica
    departamento = models.ForeignKey(
        'ubicaciones.Departamento',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Departamento asignado'
    )
    
    municipio = models.ForeignKey(
        'ubicaciones.Municipio',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Municipio asignado'
    )
    
    puesto = models.ForeignKey(
        'ubicaciones.Puesto',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Puesto asignado'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
        
    def __str__(self):
        return f"{self.get_full_name()} ({self.get_rol_display()})"
    
    def get_geographic_scope(self):
        """Retorna el ámbito geográfico del usuario"""
        if self.puesto:
            return {'type': 'puesto', 'id': self.puesto.id}
        elif self.municipio:
            return {'type': 'municipio', 'id': self.municipio.id}
        elif self.departamento:
            return {'type': 'departamento', 'id': self.departamento.id}
        else:
            return {'type': 'nacional', 'id': None}