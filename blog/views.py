from django.shortcuts import render, redirect
from django.http import HttpResponse

# Create your views here.
def index(request):
    return HttpResponse("Hello wolrd, I Am  vikram")

def details(request,posta_id):
    return HttpResponse(f"This is a post detial page.. {posta_id} ")

def new_url_view(request):
    return HttpResponse("This is a new Url Fn")

def old_url_view(request):
    return redirect("new_url")