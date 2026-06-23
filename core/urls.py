from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('alunos/', include('alunos.urls')),
    path('planos/', include('planos.urls')),
    path('acesso/', include('acesso.urls')),
    path('aulas/', include('aulas.urls')),
    path('treinos/', include('treinos.urls')),
    path('avaliacoes/', include('avaliacoes.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
