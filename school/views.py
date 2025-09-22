from django.shortcuts import render

from django.shortcuts import HttpResponse


def salomlashish(request):

    ism = input("Ismingizni kiriting: ")

    return HttpResponse(f"Assalomu alaykum hurmatli o'quvchimiz {ism}, maktabimizga xush kelibsiz!")

