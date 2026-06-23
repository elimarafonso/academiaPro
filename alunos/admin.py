from django.contrib import admin

from .models import Aluno


@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'cpf', 'email', 'telefone', 'sexo', 'ativo', 'criado_em')
    list_filter = ('sexo', 'ativo')
    search_fields = ('nome', 'cpf', 'email')
    ordering = ('nome',)
    readonly_fields = ('criado_em', 'atualizado_em')
    list_select_related = ('usuario',)

    fieldsets = (
        ('Dados Pessoais', {
            'fields': ('nome', 'cpf', 'data_nascimento', 'sexo', 'foto'),
        }),
        ('Contato', {
            'fields': ('telefone', 'email', 'endereco'),
        }),
        ('Acesso ao Sistema', {
            'fields': ('usuario', 'ativo'),
        }),
        ('Registros', {
            'fields': ('criado_em', 'atualizado_em'),
            'classes': ('collapse',),
        }),
    )
