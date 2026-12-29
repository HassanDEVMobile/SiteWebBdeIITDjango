from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

#Liste
def index(request):
    return HttpResponse("Bienvenue!")

#details et reservations 
def trajet(request,pk):
    return HttpResponse(f"Bienvenue dans le trajet {pk}")


def modifier(request,pk):
    return HttpResponse(f"modifier {pk}")


def nouveau(request):
    return HttpResponse("Nouveau")


def statistiques(request):
    return HttpResponse("Statistiques")