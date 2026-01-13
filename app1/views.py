from django.shortcuts import render, HttpResponse

# Create your views here.
def index(request):
    return HttpResponse("home page")

def about(request):
    return HttpResponse("about page")

def contact(request):
    return HttpResponse("contact page")