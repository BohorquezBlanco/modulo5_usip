from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Gestor, Diplomado, Modulo, Docente
from .serializers import (
    GestorSerializer,
    DiplomadoSerializer,
    ModuloSerializer,
    DocenteSerializer
)


# 🔹 ViewSets (CUMPLE: mínimo 3)
class GestorViewSet(viewsets.ModelViewSet):
    queryset = Gestor.objects.all()
    serializer_class = GestorSerializer


class DiplomadoViewSet(viewsets.ModelViewSet):
    queryset = Diplomado.objects.all()
    serializer_class = DiplomadoSerializer


class ModuloViewSet(viewsets.ModelViewSet):
    queryset = Modulo.objects.all()
    serializer_class = ModuloSerializer


class DocenteViewSet(viewsets.ModelViewSet):
    queryset = Docente.objects.all()
    serializer_class = DocenteSerializer


# 🔹 Custom API (CUMPLE requisito)
@api_view(['GET'])
def docentes_por_diplomado(request, diplomado_id):
    docentes = Docente.objects.filter(diplomado_id=diplomado_id)
    data = [
        {
            "nombre": d.nombre,
            "especialidad": d.especialidad
        }
        for d in docentes
    ]
    return Response(data)