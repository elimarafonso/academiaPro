from django.urls import path

from . import views

app_name = 'treinos'

urlpatterns = [
    path('ficha/<int:pk>/', views.FichaTreinoDetailView.as_view(), name='ficha'),
    path('ficha/nova/', views.FichaTreinoCreateView.as_view(), name='ficha_nova'),
    path('ficha/<int:pk>/editar/', views.FichaTreinoUpdateView.as_view(), name='ficha_editar'),
    path('ficha/<int:ficha_pk>/exercicio/novo/', views.ExercicioCreateView.as_view(), name='exercicio_novo'),
    path('exercicio/<int:pk>/editar/', views.ExercicioUpdateView.as_view(), name='exercicio_editar'),
]
