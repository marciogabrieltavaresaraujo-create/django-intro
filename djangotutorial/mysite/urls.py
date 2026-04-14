from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path('', include('polls.urls')),
]

admin.site.site_header = "Administração das Enquetes"
admin.site.site_title = "Portal Admin Enquetes"
admin.site.index_title = "Bem-vindo ao Painel de Controle"


