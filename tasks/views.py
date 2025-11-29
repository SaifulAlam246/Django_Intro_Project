from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("Welcome to my Page")

def contact(request):
    return HttpResponse("Contact Me!")

def show_task(request):
    return HttpResponse("Show Task page!!")