# Plataforma Electoral

Sistema web integral para capturar, validar, verificar y consolidar datos electorales de los formularios E-14 y E-24.

## Características Principales

- **Control de acceso basado en roles**: 6 roles diferentes con permisos específicos
- **Jerarquía geográfica**: Departamento → Municipio → Puesto → Mesa
- **Gestión de formularios**: E-14 y E-24 con carga de imágenes
- **Flujo de trabajo de aprobación**: Verificación multinivel
- **Auditoría completa**: Trazabilidad de todos los cambios
- **Reportes y análisis**: Dashboards y exportación de datos
- **Interfaz AdminLTE**: Diseño responsivo y profesional

## Roles de Usuario

1. **Testigo Electoral**: Sube formularios E-14 y E-24
2. **Coordinador de Puesto**: Revisa y aprueba formularios de testigos
3. **Coordinador Municipal**: Compara datos E-14/E-24 y genera reportes municipales
4. **Coordinador Departamental**: Consolida datos municipales
5. **Auditor**: Acceso de solo lectura para revisar procesos
6. **Área de Sistemas**: Administración completa del sistema

## Tecnologías

- **Backend**: Django 4.2+ con Django REST Framework
- **Base de Datos**: PostgreSQL (SQLite para desarrollo)
- **Frontend**: AdminLTE 3.2 con Bootstrap 5
- **Autenticación**: Django Auth + JWT
- **Reportes**: Matplotlib/Plotly, ReportLab, openpyxl

## Instalación y Configuración

### Requisitos Previos

- Python 3.8+
- PostgreSQL 14+ (opcional para desarrollo)

### Instalación

1. **Clonar el repositorio**
   ```bash
   git clone <repository-url>
   cd plataforma-electoral
   ```

2. **Crear entorno virtual**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # o
   venv\Scripts\activate     # Windows
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar variables de entorno**
   ```bash
   cp .env.example .env
   # Editar .env con tus configuraciones
   ```

5. **Ejecutar migraciones**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Crear superusuario**
   ```bash
   python create_superuser.py
   # o manualmente:
   # python manage.py createsuperuser
   ```

7. **Ejecutar servidor de desarrollo**
   ```bash
   python manage.py runserver
   ```

8. **Acceder al sistema**
   - URL: http://127.0.0.1:8000/
   - Usuario: admin
   - Contraseña: admin123

## Estructura del Proyecto

```
plataforma_electoral/
├── apps/
│   ├── usuarios/          # Gestión de usuarios y autenticación
│   ├── ubicaciones/       # Jerarquía geográfica
│   ├── formularios/       # Formularios E-14 y E-24
│   ├── verificaciones/    # Flujo de trabajo de aprobación
│   ├── reportes/          # Generación de reportes
│   ├── historial/         # Auditoría y trazabilidad
│   └── web/              # Interfaz web AdminLTE
├── templates/             # Plantillas HTML
├── static/               # Archivos estáticos
├── media/                # Archivos subidos
├── logs/                 # Archivos de log
└── plataforma_electoral/ # Configuración Django
```

## Configuración de Producción

### Variables de Entorno

```bash
# Django
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=your-domain.com

# Base de Datos
DB_NAME=plataforma_electoral
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432

# Seguridad
SESSION_TIMEOUT=3600
```

### PostgreSQL

1. **Crear base de datos**
   ```sql
   CREATE DATABASE plataforma_electoral;
   CREATE USER electoral_user WITH PASSWORD 'your-password';
   GRANT ALL PRIVILEGES ON DATABASE plataforma_electoral TO electoral_user;
   ```

2. **Actualizar configuración**
   ```bash
   # En .env
   DB_PASSWORD=your-password
   ```

## Desarrollo

### Ejecutar Tests
```bash
python manage.py test
```

### Crear Migraciones
```bash
python manage.py makemigrations
python manage.py migrate
```

### Recopilar Archivos Estáticos
```bash
python manage.py collectstatic
```

## API Endpoints

La plataforma incluye una API REST completa:

- `/api/usuarios/` - Gestión de usuarios
- `/api/ubicaciones/` - Jerarquía geográfica
- `/api/formularios/` - Formularios E-14 y E-24
- `/api/verificaciones/` - Verificaciones y aprobaciones
- `/api/reportes/` - Generación de reportes
- `/api/historial/` - Auditoría y cambios

## Seguridad

- Autenticación JWT para API
- Protección CSRF
- Validación de archivos subidos
- Restricciones geográficas por rol
- Auditoría completa de cambios
- Hash de integridad en logs

## Contribución

1. Fork del proyecto
2. Crear rama feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crear Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## Soporte

Para soporte técnico o preguntas sobre el sistema, contactar al equipo de desarrollo.