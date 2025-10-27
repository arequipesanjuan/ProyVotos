# Documento de Diseño de la Plataforma Electoral

## Resumen General

La Plataforma Electoral es una aplicación web basada en Django diseñada para manejar el ciclo de vida completo de datos electorales desde el envío de formularios hasta la consolidación departamental. El sistema implementa un flujo de trabajo de aprobación jerárquica con control de acceso basado en roles, asegurando integridad de datos y pistas de auditoría completas durante todo el proceso electoral.

### Principios Clave de Diseño

- **Seguridad Primero**: Todo acceso a datos es basado en roles con restricciones geográficas
- **Integridad de Datos**: Validación multinivel y flujos de trabajo de aprobación previenen corrupción de datos
- **Transparencia de Auditoría**: Trazabilidad completa de todos los cambios del sistema
- **Escalabilidad**: Estructura modular de aplicaciones Django soporta crecimiento y mantenimiento
- **Experiencia de Usuario**: Interfaz responsiva basada en AdminLTE para apariencia profesional

## Arquitectura

### Arquitectura de Alto Nivel

```mermaid
graph TB
    subgraph "Presentation Layer"
        UI[AdminLTE Web Interface]
        API[Django REST API]
    end
    
    subgraph "Application Layer"
        AUTH[Authentication & Authorization]
        FORMS[Form Management]
        VERIFY[Verification Workflow]
        REPORTS[Reports & Analytics]
        AUDIT[Audit System]
    end
    
    subgraph "Data Layer"
        DB[(PostgreSQL Database)]
        FILES[File Storage System]
    end
    
    UI --> AUTH
    API --> AUTH
    AUTH --> FORMS
    AUTH --> VERIFY
    AUTH --> REPORTS
    AUTH --> AUDIT
    FORMS --> DB
    VERIFY --> DB
    REPORTS --> DB
    AUDIT --> DB
    FORMS --> FILES
```

### Stack Tecnológico

- **Backend**: Django 4.2+ con Django REST Framework
- **Base de Datos**: PostgreSQL 14+
- **Frontend**: AdminLTE 3.2 con Bootstrap 5, JavaScript vanilla
- **Autenticación**: Django Auth + JWT para acceso API
- **Almacenamiento de Archivos**: Sistema de archivos local con opción para AWS S3
- **Reportes**: Matplotlib/Plotly para gráficos, ReportLab para PDFs
- **Seguridad**: HTTPS, hash de contraseñas bcrypt, protección CSRF

## Components and Interfaces

### 1. Authentication & Authorization Module (`apps/usuarios/`)

**Purpose**: Manages user authentication, role assignment, and permission enforcement.

**Key Components**:
- `CustomUser` model extending Django's AbstractUser
- Role-based permission system with geographic scope restrictions
- JWT token management for API access
- Session management with configurable timeouts

**Interfaces**:
- Login/logout endpoints
- User profile management
- Role assignment API
- Permission checking decorators

### 2. Geographic Management Module (`apps/ubicaciones/`)

**Purpose**: Manages the four-level geographic hierarchy and location-based data filtering.

**Key Components**:
- `Departamento`, `Municipio`, `Puesto`, `Mesa` models with foreign key relationships
- Geographic filtering utilities
- Location-based permission enforcement
- Bulk import/export functionality

**Interfaces**:
- CRUD APIs for all geographic entities
- Hierarchical filtering endpoints
- Location validation services
- Geographic data export utilities

### 3. Form Management Module (`apps/formularios/`)

**Purpose**: Handles E-14 and E-24 form submission, validation, and storage.

**Key Components**:
- `FormularioE14` and `FormularioE24` models with image storage
- Vote validation logic ensuring totals don't exceed voter counts
- File upload handling with format validation
- Form status management (Pendiente, Aprobado, Corregido)

**Interfaces**:
- Form submission APIs with file upload
- Vote validation services
- Form retrieval with filtering
- Image serving with access control

### 4. Verification Workflow Module (`apps/verificaciones/`)

**Purpose**: Implements the multi-level approval workflow from witness submission to departmental approval.

**Key Components**:
- `Verificacion` model tracking approval history
- Workflow state machine managing form progression
- Role-based approval permissions
- Observation and correction tracking

**Interfaces**:
- Approval/rejection APIs
- Workflow status tracking
- Observation management
- Escalation handling

### 5. Reporting & Analytics Module (`apps/reportes/`)

**Purpose**: Generates reports, dashboards, and data visualizations at all geographic levels.

**Key Components**:
- Report generation engine with multiple output formats
- Dashboard data aggregation services
- Chart generation using Matplotlib/Plotly
- Export utilities for PDF and Excel formats

**Interfaces**:
- Report generation APIs
- Dashboard data endpoints
- Chart rendering services
- Export download endpoints

### 6. Audit Trail Module (`apps/historial/`)

**Purpose**: Maintains comprehensive audit logs of all system changes for transparency and compliance.

**Key Components**:
- `HistorialCambio` model with before/after state tracking
- Automatic change detection using Django signals
- Audit log search and filtering
- Tamper-evident log storage

**Interfaces**:
- Audit log retrieval APIs
- Change tracking services
- Log search and filtering
- Audit report generation

## Data Models

### Core Entity Relationships

```mermaid
erDiagram
    Usuario ||--o{ FormularioE14 : submits
    Usuario ||--o{ Verificacion : performs
    
    Departamento ||--o{ Municipio : contains
    Municipio ||--o{ Puesto : contains
    Puesto ||--o{ Mesa : contains
    
    Mesa ||--o{ FormularioE14 : "belongs to"
    Mesa ||--o{ FormularioE24 : "belongs to"
    
    FormularioE14 ||--o{ Verificacion : "subject of"
    FormularioE24 ||--o{ Verificacion : "subject of"
    
    Usuario ||--o{ HistorialCambio : "generates"
    
    Usuario {
        int id PK
        string email UK
        string nombre
        string rol
        int departamento_id FK
        int municipio_id FK
        int puesto_id FK
        datetime created_at
        boolean is_active
    }
    
    FormularioE14 {
        int id PK
        int mesa_id FK
        int usuario_id FK
        string imagen_path
        json votos_por_partido
        int total_votantes
        int votos_nulos
        int votos_no_marcados
        string estado
        datetime fecha_subida
        text observaciones
    }
    
    Verificacion {
        int id PK
        int formulario_id FK
        int verificador_id FK
        string tipo_formulario
        string resultado
        text observaciones
        datetime fecha_verificacion
    }
```

### Key Model Specifications

**Usuario Model**:
- Extends Django's AbstractUser
- Includes geographic assignment fields
- Role field with choices for six defined roles
- Soft delete capability with is_active flag

**FormularioE14 Model**:
- JSON field for flexible vote storage by party
- Image field with custom upload path
- Status field with workflow states
- Automatic timestamp and user tracking

**Geographic Models**:
- Hierarchical structure with foreign keys
- Unique constraints on codes within parent scope
- Cascade deletion with protection for referenced entities

## Error Handling

### Validation Strategy

1. **Client-Side Validation**: JavaScript validation for immediate user feedback
2. **Server-Side Validation**: Django model and form validation as primary enforcement
3. **Database Constraints**: PostgreSQL constraints as final data integrity layer

### Error Categories

**Authentication Errors**:
- Invalid credentials → Redirect to login with error message
- Insufficient permissions → HTTP 403 with role-specific message
- Session timeout → Automatic redirect to login

**Data Validation Errors**:
- Vote count exceeds voters → Form rejection with specific field highlighting
- Missing required fields → Field-level error messages
- Invalid file formats → Upload rejection with format requirements

**System Errors**:
- Database connection issues → Graceful degradation with retry mechanisms
- File storage failures → Alternative storage attempts with user notification
- External service failures → Fallback procedures with manual override options

### Error Response Format

```json
{
    "success": false,
    "error_code": "VALIDATION_ERROR",
    "message": "Los votos totales no pueden exceder el total de votantes",
    "field_errors": {
        "total_votantes": ["Este campo es requerido"],
        "votos_partido_a": ["No puede ser mayor que total_votantes"]
    },
    "timestamp": "2024-10-27T10:30:00Z"
}
```

## Testing Strategy

### Testing Pyramid

**Unit Tests (70%)**:
- Model validation logic
- Utility functions and calculations
- Permission checking functions
- Data transformation methods

**Integration Tests (20%)**:
- API endpoint functionality
- Database transaction integrity
- File upload and storage
- Authentication workflows

**End-to-End Tests (10%)**:
- Complete user workflows from login to report generation
- Multi-role approval processes
- Critical path scenarios

### Test Data Strategy

- **Fixtures**: Predefined geographic hierarchies and user roles
- **Factories**: Dynamic test data generation using Factory Boy
- **Mocking**: External services (file storage, email notifications)
- **Database**: Separate test database with automatic cleanup

### Security Testing

- **Authentication**: Login attempts, session management, password policies
- **Authorization**: Role-based access control, geographic restrictions
- **Input Validation**: SQL injection, XSS, file upload security
- **Audit Trail**: Change tracking accuracy, log integrity

## Performance Considerations

### Database Optimization

- **Indexing**: Strategic indexes on frequently queried fields (user roles, geographic IDs, form status)
- **Query Optimization**: Select_related and prefetch_related for foreign key relationships
- **Connection Pooling**: PostgreSQL connection pooling for concurrent users
- **Caching**: Redis caching for frequently accessed geographic data and user permissions

### File Storage Optimization

- **Image Compression**: Automatic compression for uploaded form images
- **CDN Integration**: Optional CloudFront integration for faster image delivery
- **Storage Tiering**: Archive old forms to cheaper storage after electoral period

### Scalability Planning

- **Horizontal Scaling**: Stateless application design supports load balancing
- **Database Scaling**: Read replicas for reporting queries
- **Caching Strategy**: Multi-level caching (application, database, CDN)
- **Monitoring**: Application performance monitoring with alerts

## Security Architecture

### Authentication & Authorization

- **Multi-Factor Authentication**: Optional 2FA for administrative roles
- **Password Policy**: Minimum complexity requirements with regular rotation
- **Session Security**: Secure session cookies with HTTPS-only flag
- **API Security**: JWT tokens with configurable expiration

### Data Protection

- **Encryption at Rest**: Database encryption for sensitive electoral data
- **Encryption in Transit**: TLS 1.3 for all communications
- **File Security**: Uploaded images stored with access control
- **Audit Integrity**: Cryptographic hashing of audit log entries

### Access Control

- **Role-Based Permissions**: Six distinct roles with specific capabilities
- **Geographic Restrictions**: Users limited to their assigned geographic scope
- **Time-Based Access**: Optional access restrictions during non-electoral periods
- **IP Restrictions**: Optional IP whitelisting for administrative access

This design provides a robust, secure, and scalable foundation for the Electoral Platform while maintaining the flexibility needed for electoral process requirements.