from django.urls import path

from . import views

app_name = 'accounts'

urlpatterns = [
    path('', views.DashboardView.as_view(), name='home'),
    path('login/', views.AcademiaLoginView.as_view(), name='login'),
    path('logout/', views.AcademiaLogoutView.as_view(), name='logout'),
    path('perfil/', views.PerfilUpdateView.as_view(), name='perfil'),
]
