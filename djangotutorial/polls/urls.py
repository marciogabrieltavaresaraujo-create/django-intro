from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_artigos, name='lista'),
    path('artigo/<int:artigo_id>/', views.detalhe_artigo, name='detalhe'),
    path('artigo/<int:artigo_id>/comentarios/', views.comentarios, name='comentarios'),
]

