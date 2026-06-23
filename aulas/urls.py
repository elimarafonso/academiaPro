from django.urls import path

from . import views

app_name = 'aulas'

urlpatterns = [
    path('', views.AulaListView.as_view(), name='lista'),
    path('agendamento/novo/', views.AgendamentoCreateView.as_view(), name='agendamento_novo'),
    path('agendamento/<int:pk>/cancelar/', views.AgendamentoDeleteView.as_view(), name='agendamento_cancelar'),
]
