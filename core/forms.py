from django import forms
from django.forms import widgets

choises=[
    (1, "Item1"),
    (2, "Item2"),
    (3, "Item3"),
]


# ClassField подход
class UserForm(forms.Form):
    # BooleanField -> input:checkbox
    # EmailField -> input:email
    # IntegerField/DecimalField/FloatField -> input:number

    # Output: <input type="text">
    name_field = forms.CharField(label="Name", initial="Tom", help_text="Enter name", widget=widgets.TextInput(attrs={"name": "namefield"}))
    name_field2 = forms.CharField(label="Name2", widget=widgets.TextInput(attrs={"name": "namefield"}))
    
    surname_field = forms.CharField(label="Surname") #Смотрим что будет, если не указать label

    password = forms.CharField(widget=widgets.PasswordInput(), label='Password')
    
    about = forms.CharField(widget=widgets.Textarea(attrs={"class": "materialize-textarea"}))
    
    hidden = forms.CharField(widget=widgets.HiddenInput())
    hidden2 = forms.HiddenInput()

    set_item = forms.ChoiceField(choices=choises)


# Тут мы пытались назначить разным input один и тот же name, не вышло