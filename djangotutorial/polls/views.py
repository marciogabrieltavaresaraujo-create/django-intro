from django.shortcuts import render, get_object_or_404, redirect
from .models import Artigo, Comentario


def lista_artigos(request):
    artigos = Artigo.objects.all().order_by('-criado_em')
    return render(request, 'polls/lista.html', {'artigos': artigos})


def detalhe_artigo(request, artigo_id):
    artigo = get_object_or_404(Artigo, pk=artigo_id)
    return render(request, 'polls/detalhe.html', {'artigo': artigo})


def comentarios(request, artigo_id):
    artigo = get_object_or_404(Artigo, pk=artigo_id)

    if request.method == 'POST':
        texto = request.POST.get('texto')
        if texto:
            Comentario.objects.create(artigo=artigo, texto=texto)
            return redirect('comentarios', artigo_id=artigo.id)

    comentarios = Comentario.objects.filter(artigo=artigo)

    return render(request, 'polls/comentarios.html', {
        'artigo': artigo,
        'comentarios': comentarios
    })