from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'rol', 'is_active')
    list_filter = ('rol', 'is_active', 'departamento', 'municipio')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    
    fieldsets = UserAdmin.fieldsets + (
        ('Información Electoral', {
            'fields': ('rol', 'departamento', 'municipio', 'puesto')
        }),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Información Electoral', {
            'fields': ('rol', 'departamento', 'municipio', 'puesto')
        }),
    )