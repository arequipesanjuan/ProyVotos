from django.db import models
from django.core.exceptions import ValidationError


class Departamento(models.Model):
    """Modelo para departamentos"""
    
    codigo = models.CharField(
        max_length=10,
        unique=True,
        verbose_name='Código'
    )
    nombre = models.CharField(
        max_length=100,
        verbose_name='Nombre'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Departamento'
        verbose_name_plural = 'Departamentos'
        ordering = ['nombre']
        
    def __str__(self):
        return self.nombre


class Municipio(models.Model):
    """Modelo para municipios"""
    
    departamento = models.ForeignKey(
        Departamento,
        on_delete=models.CASCADE,
        related_name='municipios',
        verbose_name='Departamento'
    )
    codigo = models.CharField(
        max_length=10,
        verbose_name='Código'
    )
    nombre = models.CharField(
        max_length=100,
        verbose_name='Nombre'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Municipio'
        verbose_name_plural = 'Municipios'
        ordering = ['departamento__nombre', 'nombre']
        unique_together = ['departamento', 'codigo']
        
    def __str__(self):
        return f"{self.nombre} ({self.departamento.nombre})"


class Puesto(models.Model):
    """Modelo para puestos electorales"""
    
    municipio = models.ForeignKey(
        Municipio,
        on_delete=models.CASCADE,
        related_name='puestos',
        verbose_name='Municipio'
    )
    codigo = models.CharField(
        max_length=10,
        verbose_name='Código'
    )
    nombre = models.CharField(
        max_length=100,
        verbose_name='Nombre'
    )
    direccion = models.TextField(
        blank=True,
        verbose_name='Dirección'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Puesto'
        verbose_name_plural = 'Puestos'
        ordering = ['municipio__nombre', 'nombre']
        unique_together = ['municipio', 'codigo']
        
    def __str__(self):
        return f"{self.nombre} - {self.municipio.nombre}"


class Mesa(models.Model):
    """Modelo para mesas de votación"""
    
    puesto = models.ForeignKey(
        Puesto,
        on_delete=models.CASCADE,
        related_name='mesas',
        verbose_name='Puesto'
    )
    numero = models.CharField(
        max_length=10,
        verbose_name='Número de mesa'
    )
    total_votantes = models.PositiveIntegerField(
        default=0,
        verbose_name='Total de votantes habilitados'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Mesa'
        verbose_name_plural = 'Mesas'
        ordering = ['puesto__nombre', 'numero']
        unique_together = ['puesto', 'numero']
        
    def __str__(self):
        return f"Mesa {self.numero} - {self.puesto.nombre}"
    
    def clean(self):
        if self.total_votantes < 0:
            raise ValidationError('El total de votantes no puede ser negativo')