from django.urls import path
from . import views

app_name = 'filmes'

urlpatterns = [

    path('', views.home_view, name='home'),

    path('lista/', views.lista_view, name='lista'),

    path('detalhe/', views.detalhe_view, name='detalhe'),

]