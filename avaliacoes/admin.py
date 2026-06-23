from django.contrib import admin

from .models import AvaliacaoFisica


@admin.register(AvaliacaoFisica)
class AvaliacaoFisicaAdmin(admin.ModelAdmin):
    list_display = ('aluno', 'data', 'peso', 'altura', 'imc', 'percentual_gordura', 'instrutor')
    list_filter = ('data',)
    search_fields = ('aluno__nome', 'aluno__cpf')
    ordering = ('-data',)
    list_select_related = ('aluno', 'instrutor')
    readonly_fields = ('criado_em', 'imc')

    fieldsets = (
        ('Identificação', {
            'fields': ('aluno', 'instrutor', 'data'),
        }),
        ('Medidas Principais', {
            'fields': ('peso', 'altura', 'imc'),
        }),
        ('Composição Corporal', {
            'fields': ('percentual_gordura', 'massa_muscular'),
        }),
        ('Circunferências', {
            'fields': ('circunferencia_cintura', 'circunferencia_quadril'),
        }),
        ('Observações', {
            'fields': ('observacoes', 'criado_em'),
        }),
    )

    @admin.display(description='IMC')
    def imc(self, obj):
        return obj.imc
