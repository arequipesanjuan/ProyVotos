from django.urls import path, include
from rest_framework.routers import DefaultRouter

app_name = 'reportes'

router = DefaultRouter()

urlpatterns = [
    path('reportes/', include(router.urls)),
]