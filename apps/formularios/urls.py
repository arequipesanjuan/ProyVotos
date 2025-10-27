from django.urls import path, include
from rest_framework.routers import DefaultRouter

app_name = 'formularios'

router = DefaultRouter()

urlpatterns = [
    path('formularios/', include(router.urls)),
]