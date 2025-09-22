from django.shortcuts import render

from django.shortcuts import HttpResponse

def hello(request):
    return HttpResponse("Assalomu alaykum, Xush kelibsiz!")

def salomlash(request, ism):
    ism = input("Ismingizni kiriting: ")

    return HttpResponse(f"Assalomu alaykum {ism}, Shopga xush kelibsz!")

# Create your views here.
