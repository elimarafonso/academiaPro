from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied


class PerfilRequiredMixin(LoginRequiredMixin):
    perfis_permitidos = []

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if (
            not request.user.is_superuser
            and request.user.perfil not in self.perfis_permitidos
        ):
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)


class AdminOuRecepcionistaMixin(PerfilRequiredMixin):
    perfis_permitidos = ['admin', 'recepcionista']


class AdminOuInstrutorMixin(PerfilRequiredMixin):
    perfis_permitidos = ['admin', 'instrutor']


class SomenteAdminMixin(PerfilRequiredMixin):
    perfis_permitidos = ['admin']
