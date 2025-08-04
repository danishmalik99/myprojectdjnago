from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def hero(request):
    return render(request,"hero.html")
def base(request):
    return render(request,"base.html")
def home(request):
    return render(request,"home.html")
def about(request):
    return render(request,"about.html")
def contact(request):
    return render(request,"contact.html")
def footer(request):
    return render(request,"footer.html")