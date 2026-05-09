from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.urls import reverse

# Create your views here.
def index(request):
    title="InstaBlog ui"
    return render(request, "index.html", {'title':title})

def details(request,posta_id):
    return HttpResponse(f"This is a post detial page.. {posta_id} ")

def new_url_view(request):
    return render(request, "detail\details.html")

def old_url_view(request):
    return redirect(reverse("blog:new_url"))