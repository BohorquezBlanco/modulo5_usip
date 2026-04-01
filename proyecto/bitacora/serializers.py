from rest_framework import serializers
from .models import Gestor, Diplomado, Modulo, Docente


class GestorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gestor
        fields = '__all__'


class DiplomadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Diplomado
        fields = '__all__'


class ModuloSerializer(serializers.ModelSerializer):
    class Meta:
        model = Modulo
        fields = '__all__'


class DocenteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Docente
        fields = '__all__'