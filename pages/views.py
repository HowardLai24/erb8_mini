from django.shortcuts import render

# Create your views here.

from django.shortscuts import render
from django.http import HttpResponse

def index (request):
	return render(request,'pages/index.html') 
#	return HttpResponse (“<h1>Hello World</h1>”)

def about (request):
r	return render(request, “pages/about.html’)
#	return HttpResponse(“<h1>about</h1>’)



