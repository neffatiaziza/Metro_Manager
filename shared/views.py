from django.shortcuts import render


def index(request):
    return render(request, "shared/index.html")


def dashboard(request):
    return render(request, "shared/dashboard.html")
