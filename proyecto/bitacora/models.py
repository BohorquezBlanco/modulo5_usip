from django.db import models
from django.core.exceptions import ValidationError


#  Validacion personalizado
def validar_nombre(value):
    if value.isnumeric():
        raise ValidationError("El nombre no puede ser numérico")


class Gestor(models.Model):
    nombre = models.CharField(max_length=100, validators=[validar_nombre])
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.nombre


class Diplomado(models.Model):
    nombre = models.CharField(max_length=100)
    gestor = models.ForeignKey(
        Gestor,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='diplomados'
    )

    def clean(self):
        # Validación extra wuaaa
        if len(self.nombre) < 5:
            raise ValidationError("El diplomado debe tener al menos 5 caracteres")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nombre


class Modulo(models.Model):
    nombre = models.CharField(max_length=100)
    diplomado = models.ForeignKey(
        Diplomado,
        on_delete=models.CASCADE,
        related_name='modulos'
    )

    def clean(self):
        # Espero que funcione
        if len(self.nombre) < 5:
            raise ValidationError("El módulo debe tener al menos 5 caracteres")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.nombre} - {self.diplomado.nombre}"


class Docente(models.Model):
    nombre = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)
    diplomado = models.ForeignKey(
        Diplomado,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='docentes'
    )

    def clean(self):
        # 1
        if len(self.nombre) < 3:
            raise ValidationError("El nombre debe tener al menos 3 caracteres")

        # 2
        if self.especialidad.isnumeric():
            raise ValidationError("La especialidad no puede ser numérica")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nombre