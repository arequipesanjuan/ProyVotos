from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse


def home(request):
    """Vista principal de la Plataforma Electoral"""
    html_content = """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Plataforma Electoral</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
        <style>
            body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; }
            .card { box-shadow: 0 10px 30px rgba(0,0,0,0.3); border: none; }
            .btn-custom { background: linear-gradient(45deg, #667eea, #764ba2); border: none; }
            .btn-custom:hover { transform: translateY(-2px); transition: all 0.3s; }
        </style>
    </head>
    <body>
        <div class="container mt-5">
            <div class="row justify-content-center">
                <div class="col-md-8">
                    <div class="card">
                        <div class="card-header bg-primary text-white text-center">
                            <h1><i class="fas fa-vote-yea"></i> Plataforma Electoral</h1>
                            <p class="mb-0">Sistema Integral de Gestión Electoral</p>
                        </div>
                        <div class="card-body">
                            <div class="alert alert-success text-center">
                                <i class="fas fa-check-circle fa-2x mb-2"></i>
                                <h4>¡Servidor Django Funcionando Correctamente!</h4>
                                <p>La Plataforma Electoral está operativa en el puerto 8080</p>
                            </div>
                            
                            <div class="row text-center">
                                <div class="col-md-6 mb-3">
                                    <div class="card bg-light">
                                        <div class="card-body">
                                            <i class="fas fa-cog fa-3x text-primary mb-3"></i>
                                            <h5>Panel de Administración</h5>
                                            <p>Gestiona usuarios, roles y configuración del sistema</p>
                                            <a href="/admin/" class="btn btn-primary btn-custom">
                                                <i class="fas fa-tools"></i> Ir al Admin
                                            </a>
                                        </div>
                                    </div>
                                </div>
                                
                                <div class="col-md-6 mb-3">
                                    <div class="card bg-light">
                                        <div class="card-body">
                                            <i class="fas fa-tachometer-alt fa-3x text-success mb-3"></i>
                                            <h5>Dashboard Principal</h5>
                                            <p>Accede al panel principal de la plataforma</p>
                                            <a href="/login/" class="btn btn-success btn-custom">
                                                <i class="fas fa-sign-in-alt"></i> Iniciar Sesión
                                            </a>
                                        </div>
                                    </div>
                                </div>
                            </div>
                            
                            <div class="mt-4">
                                <h5><i class="fas fa-info-circle"></i> Información del Sistema</h5>
                                <ul class="list-group">
                                    <li class="list-group-item d-flex justify-content-between">
                                        <span><i class="fas fa-server"></i> Servidor</span>
                                        <span class="badge bg-success">Django 4.2+</span>
                                    </li>
                                    <li class="list-group-item d-flex justify-content-between">
                                        <span><i class="fas fa-globe"></i> URL</span>
                                        <span class="badge bg-info">http://127.0.0.1:8080</span>
                                    </li>
                                    <li class="list-group-item d-flex justify-content-between">
                                        <span><i class="fas fa-database"></i> Base de Datos</span>
                                        <span class="badge bg-primary">SQLite/PostgreSQL</span>
                                    </li>
                                    <li class="list-group-item d-flex justify-content-between">
                                        <span><i class="fas fa-shield-alt"></i> Estado</span>
                                        <span class="badge bg-success">Operativo</span>
                                    </li>
                                </ul>
                            </div>
                            
                            <div class="mt-4 text-center">
                                <h6><i class="fas fa-key"></i> Credenciales de Acceso</h6>
                                <div class="alert alert-info">
                                    <strong>Usuario:</strong> admin<br>
                                    <strong>Contraseña:</strong> admin123
                                </div>
                            </div>
                        </div>
                        <div class="card-footer text-center text-muted">
                            <i class="fas fa-copyright"></i> 2024 Plataforma Electoral - Sistema de Gestión Electoral
                        </div>
                    </div>
                </div>
            </div>
        </div>
        
        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
    </body>
    </html>
    """
    return HttpResponse(html_content)


@login_required
def dashboard(request):
    """Vista principal del dashboard"""
    return render(request, 'web/dashboard.html')


def login_view(request):
    """Vista de login"""
    return render(request, 'web/login.html')