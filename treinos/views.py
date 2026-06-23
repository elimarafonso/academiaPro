from django.views.generic import CreateView, DetailView, UpdateView
from django.urls import reverse_lazy

from accounts.mixins import AdminOuInstrutorMixin
from .forms import ExercicioForm, FichaTreinoEditForm, FichaTreinoForm
from .models import Exercicio, FichaTreino


class FichaTreinoDetailView(AdminOuInstrutorMixin, DetailView):
    model = FichaTreino
    template_name = 'treinos/ficha_detail.html'
    context_object_name = 'ficha'

    def get_queryset(self):
        return FichaTreino.objects.select_related('aluno', 'instrutor').prefetch_related(
            'exercicios'
        )


class FichaTreinoCreateView(AdminOuInstrutorMixin, CreateView):
    model = FichaTreino
    form_class = FichaTreinoForm
    template_name = 'treinos/ficha_form.html'

    def form_valid(self, form):
        form.instance.instrutor = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('treinos:ficha', kwargs={'pk': self.object.pk})


class FichaTreinoUpdateView(AdminOuInstrutorMixin, UpdateView):
    model = FichaTreino
    form_class = FichaTreinoEditForm
    template_name = 'treinos/ficha_form.html'

    def get_success_url(self):
        return reverse_lazy('treinos:ficha', kwargs={'pk': self.object.pk})


class ExercicioCreateView(AdminOuInstrutorMixin, CreateView):
    model = Exercicio
    form_class = ExercicioForm
    template_name = 'treinos/exercicio_form.html'

    def form_valid(self, form):
        form.instance.ficha = FichaTreino.objects.get(pk=self.kwargs['ficha_pk'])
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('treinos:ficha', kwargs={'pk': self.kwargs['ficha_pk']})


class ExercicioUpdateView(AdminOuInstrutorMixin, UpdateView):
    model = Exercicio
    form_class = ExercicioForm
    template_name = 'treinos/exercicio_form.html'

    def get_success_url(self):
        return reverse_lazy('treinos:ficha', kwargs={'pk': self.object.ficha.pk})
