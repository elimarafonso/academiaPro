from django import forms

from core.forms import aplicar_widgets_bootstrap
from .models import Usuario


class PerfilForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ('first_name', 'last_name', 'email', 'telefone', 'foto')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        aplicar_widgets_bootstrap(self)
