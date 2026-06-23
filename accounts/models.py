from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):
    PERFIL_CHOICES = [
        ('admin', 'Administrador'),
        ('recepcionista', 'Recepcionista'),
        ('instrutor', 'Instrutor'),
        ('aluno', 'Aluno'),
    ]

    perfil = models.CharField(max_length=20, choices=PERFIL_CHOICES)
    telefone = models.CharField(max_length=20, blank=True)
    foto = models.ImageField(upload_to='usuarios/', blank=True, null=True)

    class Meta:
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'

    def __str__(self):
        return f'{self.get_full_name()} ({self.get_perfil_display()})'
