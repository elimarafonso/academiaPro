from django.urls import path

from . import views

app_name = 'planos'

urlpatterns = [
    path('', views.PlanoListView.as_view(), name='lista'),
    path('matricula/nova/', views.MatriculaCreateView.as_view(), name='matricula_nova'),
    path('matricula/<int:pk>/', views.MatriculaDetailView.as_view(), name='matricula'),
    path('pagamento/<int:pk>/editar/', views.PagamentoUpdateView.as_view(), name='pagamento_editar'),
]
