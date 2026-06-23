from django import forms

from core.forms import aplicar_widgets_bootstrap
from alunos.models import Aluno
from .models import CheckIn


class CheckInForm(forms.ModelForm):
    class Meta:
        model = CheckIn
        fields = ('aluno',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['aluno'].queryset = Aluno.objects.filter(ativo=True).order_by('nome')
        aplicar_widgets_bootstrap(self)
