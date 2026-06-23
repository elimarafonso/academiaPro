from django.views.generic import CreateView, DetailView, ListView, UpdateView
from django.urls import reverse_lazy
from django.utils import timezone

from accounts.mixins import AdminOuRecepcionistaMixin, SomenteAdminMixin
from .forms import MatriculaForm, PagamentoForm
from .models import Matricula, Pagamento, Plano


class PlanoListView(AdminOuRecepcionistaMixin, ListView):
    model = Plano
    template_name = 'planos/plano_list.html'
    context_object_name = 'planos'

    def get_queryset(self):
        return Plano.objects.filter(ativo=True).order_by('valor')


class MatriculaCreateView(AdminOuRecepcionistaMixin, CreateView):
    model = Matricula
    form_class = MatriculaForm
    template_name = 'planos/matricula_form.html'

    def form_valid(self, form):
        response = super().form_valid(form)
        self._gerar_pagamentos(self.object)
        return response

    def _gerar_pagamentos(self, matricula):
        plano = matricula.plano
        for mes in range(plano.duracao_meses):
            total_meses = matricula.data_inicio.month - 1 + mes
            vencimento = matricula.data_inicio.replace(
                month=(total_meses % 12) + 1,
                year=matricula.data_inicio.year + total_meses // 12,
            )
            Pagamento.objects.create(
                matricula=matricula,
                valor=plano.valor,
                vencimento=vencimento,
            )

    def get_success_url(self):
        return reverse_lazy('alunos:detalhe', kwargs={'pk': self.object.aluno.pk})


class MatriculaDetailView(AdminOuRecepcionistaMixin, DetailView):
    model = Matricula
    template_name = 'planos/matricula_detail.html'
    context_object_name = 'matricula'

    def get_queryset(self):
        return Matricula.objects.select_related('aluno', 'plano').prefetch_related('pagamentos')


class PagamentoUpdateView(AdminOuRecepcionistaMixin, UpdateView):
    model = Pagamento
    form_class = PagamentoForm
    template_name = 'planos/pagamento_form.html'

    def form_valid(self, form):
        form.instance.recebido_por = self.request.user
        if form.instance.status == 'pago' and not form.instance.data_pagamento:
            form.instance.data_pagamento = timezone.now().date()
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('planos:matricula', kwargs={'pk': self.object.matricula.pk})
