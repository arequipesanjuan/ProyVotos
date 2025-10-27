from django.urls import path, include
from rest_framework.routers import DefaultRouter

app_name = 'historial'

router = DefaultRouter()

urlpatterns = [
    path('historial/', include(router.urls)),
]