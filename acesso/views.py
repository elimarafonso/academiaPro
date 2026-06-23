from django.views.generic import CreateView, ListView, UpdateView
from django.urls import reverse_lazy
from django.utils import timezone

from accounts.mixins import AdminOuRecepcionistaMixin
from .forms import CheckInForm
from .models import CheckIn


class CheckInListView(AdminOuRecepcionistaMixin, ListView):
    model = CheckIn
    template_name = 'acesso/checkin_list.html'
    context_object_name = 'checkins'
    paginate_by = 30

    def get_queryset(self):
        return CheckIn.objects.select_related('aluno', 'registrado_por').order_by('-entrada')


class CheckInCreateView(AdminOuRecepcionistaMixin, CreateView):
    model = CheckIn
    form_class = CheckInForm
    template_name = 'acesso/checkin_form.html'
    success_url = reverse_lazy('acesso:lista')

    def form_valid(self, form):
        form.instance.registrado_por = self.request.user
        return super().form_valid(form)


class CheckOutUpdateView(AdminOuRecepcionistaMixin, UpdateView):
    model = CheckIn
    fields = ()
    template_name = 'acesso/checkout_form.html'
    success_url = reverse_lazy('acesso:lista')

    def form_valid(self, form):
        form.instance.saida = timezone.now()
        return super().form_valid(form)
