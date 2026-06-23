from django.db import models
from django.conf import settings

from alunos.models import Aluno


class AvaliacaoFisica(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE, related_name='avaliacoes')
    instrutor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='avaliacoes_realizadas',
    )
    data = models.DateField()
    peso = models.DecimalField(max_digits=5, decimal_places=2, help_text='kg')
    altura = models.DecimalField(max_digits=4, decimal_places=2, help_text='metros')
    percentual_gordura = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    massa_muscular = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, help_text='kg')
    circunferencia_cintura = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, help_text='cm')
    circunferencia_quadril = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, help_text='cm')
    observacoes = models.TextField(blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Avaliação Física'
        verbose_name_plural = 'Avaliações Físicas'
        ordering = ['-data']

    def __str__(self):
        return f'{self.aluno} — {self.data:%d/%m/%Y}'

    @property
    def imc(self):
        if self.altura and self.peso:
            return round(float(self.peso) / (float(self.altura) ** 2), 2)
        return None
