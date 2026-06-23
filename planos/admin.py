from django.contrib import admin

from .models import Pagamento, Matricula, Plano


class PagamentoInline(admin.TabularInline):
    model = Pagamento
    extra = 0
    fields = ('vencimento', 'valor', 'status', 'forma_pagamento', 'data_pagamento')
    readonly_fields = ('vencimento', 'valor')


@admin.register(Plano)
class PlanoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'valor', 'duracao_meses', 'ativo')
    list_filter = ('ativo',)
    search_fields = ('nome',)
    ordering = ('valor',)


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ('aluno', 'plano', 'data_inicio', 'data_fim', 'status')
    list_filter = ('status', 'plano')
    search_fields = ('aluno__nome', 'aluno__cpf')
    ordering = ('-criado_em',)
    list_select_related = ('aluno', 'plano')
    inlines = (PagamentoInline,)

    fieldsets = (
        ('Vínculo', {
            'fields': ('aluno', 'plano'),
        }),
        ('Período', {
            'fields': ('data_inicio', 'data_fim', 'status'),
        }),
    )


@admin.register(Pagamento)
class PagamentoAdmin(admin.ModelAdmin):
    list_display = (
        'get_aluno', 'vencimento', 'valor', 'status', 'forma_pagamento', 'data_pagamento',
    )
    list_filter = ('status', 'forma_pagamento')
    search_fields = ('matricula__aluno__nome', 'matricula__aluno__cpf')
    ordering = ('vencimento',)
    list_select_related = ('matricula__aluno', 'recebido_por')
    readonly_fields = ('matricula',)

    @admin.display(description='Aluno', ordering='matricula__aluno__nome')
    def get_aluno(self, obj):
        return obj.matricula.aluno.nome
