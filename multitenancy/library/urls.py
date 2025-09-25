from django.urls import path, include
from . import views

urlpatterns = [
    path("authors/", views.AuthorListView.as_view(), name="list_authors"),
    path("login/", views.login_view, name="login"),
    path("register/", views.register, name="register"),
    path("books/", views.BookListView.as_view(), name="list_books"),
    path("", views.index, name="index")
]