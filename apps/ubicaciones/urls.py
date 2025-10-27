from django.urls import path, include
from rest_framework.routers import DefaultRouter

app_name = 'ubicaciones'

router = DefaultRouter()

urlpatterns = [
    path('ubicaciones/', include(router.urls)),
]