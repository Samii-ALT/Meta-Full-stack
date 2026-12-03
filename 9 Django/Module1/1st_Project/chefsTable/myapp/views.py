from django.shortcuts import render
from .forms import InputForm
# Create your views here.
from django.http import HttpResponse

context = {"about" : "This is about section of little lemon website which is dynamically created"}

def home(request):
    return HttpResponse("Welcome to Little Lemon!")
def about(request):
    return render(request, 'about.html', context)
def menu(request):
    return HttpResponse("Menu for little lemon")
def book(request):
    return HttpResponse("Make a booking")
def show_form(request):
    form = InputForm()
    context = {'form': form}
    return render(request, "form.html", context)