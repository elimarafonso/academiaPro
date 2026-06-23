from django.db import models
from django.conf import settings

from alunos.models import Aluno


class FichaTreino(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE, related_name='fichas_treino')
    instrutor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='fichas_criadas',
    )
    nome = models.CharField(max_length=100)
    objetivo = models.CharField(max_length=255, blank=True)
    ativa = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Ficha de Treino'
        verbose_name_plural = 'Fichas de Treino'
        ordering = ['-criado_em']

    def __str__(self):
        return f'{self.aluno} — {self.nome}'


class Exercicio(models.Model):
    GRUPO_CHOICES = [
        ('peito', 'Peito'),
        ('costas', 'Costas'),
        ('ombro', 'Ombro'),
        ('biceps', 'Bíceps'),
        ('triceps', 'Tríceps'),
        ('abdomen', 'Abdômen'),
        ('gluteo', 'Glúteo'),
        ('quadriceps', 'Quadríceps'),
        ('posterior', 'Posterior de coxa'),
        ('panturrilha', 'Panturrilha'),
        ('cardio', 'Cardio'),
        ('outro', 'Outro'),
    ]

    ficha = models.ForeignKey(FichaTreino, on_delete=models.CASCADE, related_name='exercicios')
    nome = models.CharField(max_length=100)
    grupo_muscular = models.CharField(max_length=20, choices=GRUPO_CHOICES)
    series = models.PositiveSmallIntegerField()
    repeticoes = models.CharField(max_length=20)
    carga = models.CharField(max_length=20, blank=True)
    descanso_segundos = models.PositiveSmallIntegerField(default=60)
    observacao = models.TextField(blank=True)
    ordem = models.PositiveSmallIntegerField(default=0)

    class Meta:
        verbose_name = 'Exercício'
        verbose_name_plural = 'Exercícios'
        ordering = ['ordem']

    def __str__(self):
        return f'{self.nome} ({self.get_grupo_muscular_display()})'
