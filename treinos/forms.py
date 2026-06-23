from django import forms

from core.forms import aplicar_widgets_bootstrap
from .models import Exercicio, FichaTreino


class FichaTreinoForm(forms.ModelForm):
    class Meta:
        model = FichaTreino
        fields = ('aluno', 'nome', 'objetivo')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        aplicar_widgets_bootstrap(self)


class FichaTreinoEditForm(forms.ModelForm):
    class Meta:
        model = FichaTreino
        fields = ('nome', 'objetivo', 'ativa')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        aplicar_widgets_bootstrap(self)


class ExercicioForm(forms.ModelForm):
    class Meta:
        model = Exercicio
        fields = (
            'nome', 'grupo_muscular', 'series', 'repeticoes',
            'carga', 'descanso_segundos', 'observacao', 'ordem',
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        aplicar_widgets_bootstrap(self)
