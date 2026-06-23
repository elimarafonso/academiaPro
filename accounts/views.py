from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.views.generic import UpdateView
from django.urls import reverse_lazy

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
