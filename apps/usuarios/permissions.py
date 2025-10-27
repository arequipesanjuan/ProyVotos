from rest_framework import permissions


class IsTestigoElectoral(permissions.BasePermission):
    """Permiso para Testigos Electorales"""
    
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.rol == 'testigo'


class IsCoordinadorPuesto(permissions.BasePermission):
    """Permiso para Coordinadores de Puesto"""
    
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.rol == 'coordinador_puesto'


class IsCoordinadorMunicipal(permissions.BasePermission):
    """Permiso para Coordinadores Municipales"""
    
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.rol == 'coordinador_municipal'


class IsCoordinadorDepartamental(permissions.BasePermission):
    """Permiso para Coordinadores Departamentales"""
    
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.rol == 'coordinador_departamental'


class IsAuditor(permissions.BasePermission):
    """Permiso para Auditores"""
    
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.rol == 'auditor'


class IsSistemas(permissions.BasePermission):
    """Permiso para Área de Sistemas"""
    
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.rol == 'sistemas'


class HasGeographicScope(permissions.BasePermission):
    """Verifica que el usuario tenga acceso al ámbito geográfico solicitado"""
    
    def has_object_permission(self, request, view, obj):
        user_scope = request.user.get_geographic_scope()
        
        # Área de Sistemas tiene acceso completo
        if request.user.rol == 'sistemas':
            return True
            
        # Verificar ámbito geográfico según el objeto
        if hasattr(obj, 'departamento'):
            if user_scope['type'] == 'departamento':
                return user_scope['id'] == obj.departamento.id
        
        if hasattr(obj, 'municipio'):
            if user_scope['type'] == 'municipio':
                return user_scope['id'] == obj.municipio.id
            elif user_scope['type'] == 'departamento':
                return user_scope['id'] == obj.municipio.departamento.id
                
        if hasattr(obj, 'puesto'):
            if user_scope['type'] == 'puesto':
                return user_scope['id'] == obj.puesto.id
            elif user_scope['type'] == 'municipio':
                return user_scope['id'] == obj.puesto.municipio.id
            elif user_scope['type'] == 'departamento':
                return user_scope['id'] == obj.puesto.municipio.departamento.id
                
        return False