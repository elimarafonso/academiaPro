from django.views.generic import CreateView, DeleteView, ListView
from django.urls import reverse_lazy

from accounts.mixins import AdminOuRecepcionistaMixin
from .forms import AgendamentoForm
from .models import Agendamento, Aula, Modalidade


class AulaListView(AdminOuRecepcionistaMixin, ListView):
    model = Aula
    template_name = 'aulas/aula_list.html'
    context_object_name = 'aulas'

    def get_queryset(self):
        return (
            Aula.objects
            .select_related('modalidade', 'instrutor')
            .filter(ativa=True)
            .order_by('dia_semana', 'horario_inicio')
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['modalidades'] = Modalidade.objects.filter(ativa=True)
        return context


class AgendamentoCreateView(AdminOuRecepcionistaMixin, CreateView):
    model = Agendamento
    form_class = AgendamentoForm
    template_name = 'aulas/agendamento_form.html'
    success_url = reverse_lazy('aulas:lista')


class AgendamentoDeleteView(AdminOuRecepcionistaMixin, DeleteView):
    model = Agendamento
    template_name = 'aulas/agendamento_confirm_delete.html'
    success_url = reverse_lazy('aulas:lista')

    def get_queryset(self):
        return Agendamento.objects.select_related('aluno', 'aula__modalidade')
