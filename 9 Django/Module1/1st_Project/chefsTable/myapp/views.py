from django.shortcuts import render
from .forms import DemoForm
# Create your views here.
from django.http import HttpResponse


def home(request):
    return HttpResponse("Welcome to Little Lemon!")
def about(request):
    return HttpResponse("About us")
def menu(request):
    return HttpResponse("Menu for little lemon")
def book(request):
    return HttpResponse("Make a booking")
def show_form(request):
    if request.method == 'POST':
        form = DemoForm(request.POST)
        if form.is_valid():
            user_name = form.cleaned_data['name']
            return HttpResponse(f"Thank you {user_name}. Your form is submitted")
    else:
        form = DemoForm()
        return render(request, 'form.html', {'form': form})