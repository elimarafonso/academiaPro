from django.contrib import admin

from .models import CheckIn


@admin.register(CheckIn)
class CheckInAdmin(admin.ModelAdmin):
    list_display = ('aluno', 'entrada', 'saida', 'duracao', 'registrado_por')
    list_filter = ('entrada',)
    search_fields = ('aluno__nome', 'aluno__cpf')
    ordering = ('-entrada',)
    list_select_related = ('aluno', 'registrado_por')
    readonly_fields = ('entrada',)

    fieldsets = (
        ('Aluno', {
            'fields': ('aluno', 'registrado_por'),
        }),
        ('Registro', {
            'fields': ('entrada', 'saida'),
        }),
    )
