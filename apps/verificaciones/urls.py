from django.urls import path, include
from rest_framework.routers import DefaultRouter

app_name = 'verificaciones'

router = DefaultRouter()

urlpatterns = [
    path('verificaciones/', include(router.urls)),
]