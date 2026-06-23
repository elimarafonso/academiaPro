from django.urls import path

from . import views

app_name = 'avaliacoes'

urlpatterns = [
    path('aluno/<int:aluno_pk>/', views.AvaliacaoListView.as_view(), name='lista'),
    path('<int:pk>/', views.AvaliacaoDetailView.as_view(), name='detalhe'),
    path('aluno/<int:aluno_pk>/nova/', views.AvaliacaoCreateView.as_view(), name='nova'),
]
