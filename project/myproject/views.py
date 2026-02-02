from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("index")

def contact(request):
    return HttpResponse("contact")

def about(request):
    return HttpResponse("about us")

def skill(request):
    return HttpResponse("skill us")

def project(request):
    return HttpResponse("project")
