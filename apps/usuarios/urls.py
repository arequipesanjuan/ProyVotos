from django.urls import path, include
from rest_framework.routers import DefaultRouter

app_name = 'usuarios'

router = DefaultRouter()

urlpatterns = [
    path('usuarios/', include(router.urls)),
]