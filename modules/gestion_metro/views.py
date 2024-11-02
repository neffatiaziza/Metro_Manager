from django.shortcuts import render


def index_metro(request):
    return render(request, 'gestion_metro/index.html')


