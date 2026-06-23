from django.db import models
from django.conf import settings

from alunos.models import Aluno


class Modalidade(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    descricao = models.TextField(blank=True)
    ativa = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Modalidade'
        verbose_name_plural = 'Modalidades'
        ordering = ['nome']

    def __str__(self):
        return self.nome


class Aula(models.Model):
    DIAS_CHOICES = [
        (0, 'Segunda-feira'),
        (1, 'Terça-feira'),
        (2, 'Quarta-feira'),
        (3, 'Quinta-feira'),
        (4, 'Sexta-feira'),
        (5, 'Sábado'),
        (6, 'Domingo'),
    ]

    modalidade = models.ForeignKey(Modalidade, on_delete=models.PROTECT, related_name='aulas')
    instrutor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='aulas_ministradas',
        limit_choices_to={'perfil': 'instrutor'},
    )
    dia_semana = models.PositiveSmallIntegerField(choices=DIAS_CHOICES)
    horario_inicio = models.TimeField()
    horario_fim = models.TimeField()
    capacidade = models.PositiveSmallIntegerField()
    ativa = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Aula'
        verbose_name_plural = 'Aulas'
        ordering = ['dia_semana', 'horario_inicio']

    def __str__(self):
        return f'{self.modalidade} — {self.get_dia_semana_display()} {self.horario_inicio:%H:%M}'

    @property
    def vagas_disponiveis(self):
        agendados = self.agendamentos.filter(cancelado=False).count()
        return self.capacidade - agendados


class Agendamento(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE, related_name='agendamentos')
    aula = models.ForeignKey(Aula, on_delete=models.CASCADE, related_name='agendamentos')
    data = models.DateField()
    cancelado = models.BooleanField(default=False)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Agendamento'
        verbose_name_plural = 'Agendamentos'
        unique_together = ('aluno', 'aula', 'data')
        ordering = ['data', 'aula__horario_inicio']

    def __str__(self):
        return f'{self.aluno} — {self.aula} em {self.data:%d/%m/%Y}'
