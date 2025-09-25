from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User, Group, Permission
from django.views.generic import ListView
from .models import Book, Author
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import permission_required
from django.contrib.auth.mixins import PermissionRequiredMixin


# Create your views here.

def index(request):
    return render(request, 'library/home.html')


class AuthorListView(PermissionRequiredMixin, ListView):
    model = Author
    template_name = "library/list_authors.html"
    context_object_name = "authors"
    permission_required = "library.add_book"
    

class BookListView(ListView):
    model = Book
    template_name = "library/list_books.html"
    context_object_name = "books"

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)            
            return redirect('list_authors')
    else:
        form = UserCreationForm()
    return render(request, 'library/register.html', {'form': form})

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, request.POST)
        
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('list_books')
        else:
            form = AuthenticationForm()
        return render(request, 'library/login.html')

def logout(request):
    logout(request)
    return render(request, 'library/logout.html')
            
