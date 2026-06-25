import datetime

from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.views.generic import UpdateView, TemplateView
from django.urls import reverse_lazy
from django.utils import timezone

from .forms import PerfilForm
from .models import Usuario


class AcademiaLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True


class AcademiaLogoutView(LogoutView):
    next_page = reverse_lazy('accounts:login')


class PerfilUpdateView(LoginRequiredMixin, UpdateView):
    model = Usuario
    form_class = PerfilForm
    template_name = 'accounts/perfil_form.html'
    success_url = reverse_lazy('accounts:perfil')

    def get_object(self):
        return self.request.user


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'home.html'
    login_url = reverse_lazy('accounts:login')

    def get_context_data(self, **kwargs):
        from alunos.models import Aluno
        from acesso.models import CheckIn
        from planos.models import Matricula, Pagamento
        from aulas.models import Aula, Agendamento

        ctx = super().get_context_data(**kwargs)
        hoje = timezone.localdate()
        dia_semana = hoje.weekday()

        ctx['total_alunos'] = Aluno.objects.filter(ativo=True).count()
        ctx['checkins_hoje'] = CheckIn.objects.filter(
            entrada__date=hoje
        ).select_related('aluno').order_by('-entrada')[:10]
        ctx['total_checkins_hoje'] = CheckIn.objects.filter(entrada__date=hoje).count()
        ctx['matriculas_ativas'] = Matricula.objects.filter(status='ativa').count()
        ctx['pagamentos_pendentes'] = Pagamento.objects.filter(
            status__in=['pendente', 'atrasado']
        ).count()
        ctx['pagamentos_atrasados'] = Pagamento.objects.filter(status='atrasado').count()
        ctx['aulas_hoje'] = Aula.objects.filter(
            dia_semana=dia_semana, ativa=True
        ).select_related('modalidade', 'instrutor').order_by('horario_inicio')
        ctx['hoje'] = hoje

        return ctx
