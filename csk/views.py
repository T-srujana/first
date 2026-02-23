from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse("<h1>Ms Dhoni is the captain of CSK</h1>")

def vicecaptain(request):
    return HttpResponse("<h1>Ravindra Jadeja is the vice captain of CSK</h1>")