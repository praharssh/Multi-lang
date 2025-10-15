from django.shortcuts import render

def home(request):
    return render(request, "pages/home.html", {"username": "John"})

def about(request):
    return render(request, "pages/about.html", {"username": "John"})

def contact(request):
    return render(request, "pages/contact.html", {"username": "John"})
