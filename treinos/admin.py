from django.contrib import admin

from .models import Exercicio, FichaTreino


class ExercicioInline(admin.TabularInline):
    model = Exercicio
    extra = 1
    fields = ('ordem', 'nome', 'grupo_muscular', 'series', 'repeticoes', 'carga', 'descanso_segundos')
    ordering = ('ordem',)


@admin.register(FichaTreino)
class FichaTreinoAdmin(admin.ModelAdmin):
    list_display = ('aluno', 'nome', 'objetivo', 'instrutor', 'ativa', 'criado_em')
    list_filter = ('ativa',)
    search_fields = ('aluno__nome', 'nome', 'objetivo')
    ordering = ('-criado_em',)
    list_select_related = ('aluno', 'instrutor')
    readonly_fields = ('criado_em', 'atualizado_em')
    inlines = (ExercicioInline,)

    fieldsets = (
        ('Identificação', {
            'fields': ('aluno', 'instrutor', 'nome', 'objetivo', 'ativa'),
        }),
        ('Registros', {
            'fields': ('criado_em', 'atualizado_em'),
            'classes': ('collapse',),
        }),
    )


@admin.register(Exercicio)
class ExercicioAdmin(admin.ModelAdmin):
    list_display = ('nome', 'get_aluno', 'grupo_muscular', 'series', 'repeticoes', 'ordem')
    list_filter = ('grupo_muscular',)
    search_fields = ('nome', 'ficha__aluno__nome')
    ordering = ('ficha', 'ordem')
    list_select_related = ('ficha__aluno',)

    @admin.display(description='Aluno', ordering='ficha__aluno__nome')
    def get_aluno(self, obj):
        return obj.ficha.aluno.nome
