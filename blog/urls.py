from django.urls import path
from . import views

app_name = "blog"

urlpatterns =[
    path("", views.index, name="index"),
    path("post/<str:posta_id>", views.details, name="post Detials"),
    path("old_url/", views.old_url_view, name="old_url"),
    path("new_urlllllll", views.new_url_view, name="new_url"),
]