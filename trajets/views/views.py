from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

#Liste
def index(request):
    return render(request,'trajets/index.html')

#details et reservations 
def trajet(request,pk):
    return render(request,'trajets/trajet.html')


def modifier(request,pk):
    return render(request,'trajets/formulaire.html')


def nouveau(request):
    return render(request,'trajets/formulaire.html')


def statistiques(request):
    return render(request,'trajets/statistiques.html')




