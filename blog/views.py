from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index(request):
    return HttpResponse("Hello wolrd, I Am  vikram")

def details(request):
    return HttpResponse("This is a post detial page..")