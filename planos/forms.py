from django import forms

from core.forms import aplicar_widgets_bootstrap
from .models import Matricula, Pagamento


class MatriculaForm(forms.ModelForm):
    class Meta:
        model = Matricula
        fields = ('aluno', 'plano', 'data_inicio', 'data_fim')
        widgets = {
            'data_inicio': forms.DateInput(attrs={'type': 'date'}),
            'data_fim': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        aplicar_widgets_bootstrap(self)


class PagamentoForm(forms.ModelForm):
    class Meta:
        model = Pagamento
        fields = ('status', 'forma_pagamento', 'data_pagamento', 'observacao')
        widgets = {
            'data_pagamento': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        aplicar_widgets_bootstrap(self)
