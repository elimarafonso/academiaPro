from django.contrib import admin

from .models import Agendamento, Aula, Modalidade


@admin.register(Modalidade)
class ModalidadeAdmin(admin.ModelAdmin):
    list_display = ('nome', 'ativa')
    list_filter = ('ativa',)
    search_fields = ('nome',)
    ordering = ('nome',)


class AgendamentoInline(admin.TabularInline):
    model = Agendamento
    extra = 0
    fields = ('aluno', 'data', 'cancelado')
    list_select_related = ('aluno',)


@admin.register(Aula)
class AulaAdmin(admin.ModelAdmin):
    list_display = (
        'modalidade', 'instrutor', 'get_dia_semana_display',
        'horario_inicio', 'horario_fim', 'capacidade', 'vagas_disponiveis', 'ativa',
    )
    list_filter = ('modalidade', 'dia_semana', 'ativa')
    search_fields = ('modalidade__nome', 'instrutor__first_name', 'instrutor__last_name')
    ordering = ('dia_semana', 'horario_inicio')
    list_select_related = ('modalidade', 'instrutor')
    inlines = (AgendamentoInline,)

    @admin.display(description='Dia')
    def get_dia_semana_display(self, obj):
        return obj.get_dia_semana_display()

    @admin.display(description='Vagas')
    def vagas_disponiveis(self, obj):
        return obj.vagas_disponiveis


@admin.register(Agendamento)
class AgendamentoAdmin(admin.ModelAdmin):
    list_display = ('aluno', 'aula', 'data', 'cancelado', 'criado_em')
    list_filter = ('cancelado', 'aula__modalidade', 'data')
    search_fields = ('aluno__nome', 'aluno__cpf')
    ordering = ('data', 'aula__horario_inicio')
    list_select_related = ('aluno', 'aula__modalidade', 'aula__instrutor')
