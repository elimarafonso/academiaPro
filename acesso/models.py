from django.db import models
from django.conf import settings

from alunos.models import Aluno


class CheckIn(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE, related_name='checkins')
    entrada = models.DateTimeField(auto_now_add=True)
    saida = models.DateTimeField(null=True, blank=True)
    registrado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='checkins_registrados',
    )

    class Meta:
        verbose_name = 'Check-in'
        verbose_name_plural = 'Check-ins'
        ordering = ['-entrada']

    def __str__(self):
        return f'{self.aluno} — {self.entrada:%d/%m/%Y %H:%M}'

    @property
    def duracao(self):
        if self.saida:
            return self.saida - self.entrada
        return None
