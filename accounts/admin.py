from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Usuario


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    list_display = ('username', 'get_full_name', 'email', 'perfil', 'is_active')
    list_filter = ('perfil', 'is_active', 'is_staff')
    search_fields = ('username', 'first_name', 'last_name', 'email')
    ordering = ('first_name', 'last_name')

    fieldsets = UserAdmin.fieldsets + (
        ('Dados AcademiaPro', {
            'fields': ('perfil', 'telefone', 'foto'),
        }),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Dados AcademiaPro', {
            'fields': ('perfil', 'telefone'),
        }),
    )
