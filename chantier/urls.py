from django.urls import path, include

from rest_framework.routers import DefaultRouter

from .views import (
    ChantierViewSet,
    EtapeTravauxViewSet
)

router = DefaultRouter()

router.register(r'chantiers', ChantierViewSet)
router.register(r'etapes', EtapeTravauxViewSet)

urlpatterns = [
    path('', include(router.urls)),
]