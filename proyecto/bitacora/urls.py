from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    GestorViewSet,
    DiplomadoViewSet,
    ModuloViewSet,
    DocenteViewSet,
    docentes_por_diplomado
)

router = DefaultRouter()
router.register(r'gestores', GestorViewSet)
router.register(r'diplomados', DiplomadoViewSet)
router.register(r'modulos', ModuloViewSet)
router.register(r'docentes', DocenteViewSet)

urlpatterns = [
    path('', include(router.urls)),

    # 🔹 Custom API
    path(
        'docentes-por-diplomado/<int:diplomado_id>/',
        docentes_por_diplomado
    ),
]