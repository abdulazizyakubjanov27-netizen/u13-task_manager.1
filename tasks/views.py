from django.http import JsonResponse
from django.shortcuts import render

def salom(request):
    return JsonResponse({'message': 'Hello, world!'})
