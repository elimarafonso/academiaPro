from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView
from django.urls import reverse_lazy

from accounts.mixins import AdminOuRecepcionistaMixin
from .forms import AlunoEditForm, AlunoForm
from .models import Aluno


class AlunoListView(AdminOuRecepcionistaMixin, ListView):
    model = Aluno
    template_name = 'alunos/aluno_list.html'
    context_object_name = 'alunos'
    paginate_by = 20

    def get_queryset(self):
        qs = Aluno.objects.select_related('usuario').order_by('nome')
        busca = self.request.GET.get('q')
        if busca:
            qs = qs.filter(nome__icontains=busca) | qs.filter(cpf__icontains=busca)
        return qs


class AlunoDetailView(AdminOuRecepcionistaMixin, DetailView):
    model = Aluno
    template_name = 'alunos/aluno_detail.html'
    context_object_name = 'aluno'

    def get_queryset(self):
        return Aluno.objects.select_related('usuario').prefetch_related(
            'matriculas__plano',
            'matriculas__pagamentos',
            'checkins',
            'fichas_treino',
            'avaliacoes',
        )


class AlunoCreateView(AdminOuRecepcionistaMixin, CreateView):
    model = Aluno
    form_class = AlunoForm
    template_name = 'alunos/aluno_form.html'
    success_url = reverse_lazy('alunos:lista')


class AlunoUpdateView(AdminOuRecepcionistaMixin, UpdateView):
    model = Aluno
    form_class = AlunoEditForm
    template_name = 'alunos/aluno_form.html'

    def get_success_url(self):
        return reverse_lazy('alunos:detalhe', kwargs={'pk': self.object.pk})


class AlunoDeleteView(AdminOuRecepcionistaMixin, DeleteView):
    model = Aluno
    template_name = 'alunos/aluno_confirm_delete.html'
    success_url = reverse_lazy('alunos:lista')
