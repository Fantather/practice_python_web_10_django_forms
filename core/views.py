from django.http import HttpRequest, HttpResponse, HttpResponseNotAllowed
from django.shortcuts import render, redirect
from . import forms

# Create your views here.
def index(request: HttpRequest):
    if request.method == 'GET':
        return render(request, "django_form.html", {"form":forms.UserForm()})
    else:
        return HttpResponseNotAllowed(['GET', 'POST'])
    
# Обработка и списка и единичного значения
def postuser(request: HttpRequest):
    if request.method == 'POST':
        name = request.POST.getlist('name_field', None)
        surname = request.POST.get('surname_field')
        print("NAAAAME:", name)
        
        if not name or not name[0] or not name[1] or not surname:
            return render(request, 'user_page.html', {"error_message": "All fields required"})
        
        return render(request, "user_page.html", {
            "name": name[0] + " " + name[1], 
            "surname": surname
        })

    else:
        return HttpResponseNotAllowed(['POST'])
    


