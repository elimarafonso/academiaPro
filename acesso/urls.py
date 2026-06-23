from django.urls import path

from . import views

app_name = 'acesso'

urlpatterns = [
    path('', views.CheckInListView.as_view(), name='lista'),
    path('entrada/', views.CheckInCreateView.as_view(), name='entrada'),
    path('<int:pk>/saida/', views.CheckOutUpdateView.as_view(), name='saida'),
]
