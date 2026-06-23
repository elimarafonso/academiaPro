from django import forms

from core.forms import aplicar_widgets_bootstrap
from .models import AvaliacaoFisica


class AvaliacaoFisicaForm(forms.ModelForm):
    class Meta:
        model = AvaliacaoFisica
        fields = (
            'data', 'peso', 'altura',
            'percentual_gordura', 'massa_muscular',
            'circunferencia_cintura', 'circunferencia_quadril',
            'observacoes',
        )
        widgets = {
            'data': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        aplicar_widgets_bootstrap(self)
