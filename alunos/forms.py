from django import forms

from core.forms import aplicar_widgets_bootstrap
from .models import Aluno


class AlunoForm(forms.ModelForm):
    class Meta:
        model = Aluno
        fields = (
            'nome', 'cpf', 'data_nascimento', 'sexo',
            'telefone', 'email', 'endereco', 'foto',
        )
        widgets = {
            'data_nascimento': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        aplicar_widgets_bootstrap(self)


class AlunoEditForm(AlunoForm):
    class Meta(AlunoForm.Meta):
        fields = AlunoForm.Meta.fields + ('ativo',)
