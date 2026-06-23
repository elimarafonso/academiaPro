from django.views.generic import CreateView, DetailView, ListView
from django.urls import reverse_lazy

from accounts.mixins import AdminOuInstrutorMixin
from alunos.models import Aluno
from .forms import AvaliacaoFisicaForm
from .models import AvaliacaoFisica


class AvaliacaoListView(AdminOuInstrutorMixin, ListView):
    model = AvaliacaoFisica
    template_name = 'avaliacoes/avaliacao_list.html'
    context_object_name = 'avaliacoes'

    def get_queryset(self):
        return (
            AvaliacaoFisica.objects
            .select_related('aluno', 'instrutor')
            .filter(aluno_id=self.kwargs['aluno_pk'])
            .order_by('-data')
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['aluno'] = Aluno.objects.get(pk=self.kwargs['aluno_pk'])
        return context


class AvaliacaoDetailView(AdminOuInstrutorMixin, DetailView):
    model = AvaliacaoFisica
    template_name = 'avaliacoes/avaliacao_detail.html'
    context_object_name = 'avaliacao'

    def get_queryset(self):
        return AvaliacaoFisica.objects.select_related('aluno', 'instrutor')


class AvaliacaoCreateView(AdminOuInstrutorMixin, CreateView):
    model = AvaliacaoFisica
    form_class = AvaliacaoFisicaForm
    template_name = 'avaliacoes/avaliacao_form.html'

    def form_valid(self, form):
        form.instance.aluno = Aluno.objects.get(pk=self.kwargs['aluno_pk'])
        form.instance.instrutor = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('avaliacoes:detalhe', kwargs={'pk': self.object.pk})
