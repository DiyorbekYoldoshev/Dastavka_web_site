from django import forms
from user.models import *

class CategoryForm(forms.ModelForm):
    model = Category
    fields = ('name',)
    widgets = {
        'name': forms.TextInput(attrs={'class':'form-control'})
    }
