from django import forms
from user.models import *

class CategoryForm(forms.ModelForm):

    class Meta:
        model = Category
        fields = "__all__"
        widgets = {
            'title':forms.TextInput(attrs={'class':'form-control'})
        }

class ProductForm(forms.ModelForm):

    class Meta:
        model = Product
        fields = "__all__"
        widgets = {
            'title':forms.TextInput(attrs={'class':'form-control'}),
            'category':forms.Select(attrs={'class':'form-control'}),
            'description': forms.TextInput(attrs={'class':'form-control'}),
            'price': forms.NumberInput(attrs={'class':'form-control'}),
            'cost': forms.NumberInput(attrs={'class':'form-control'}),
            'image': forms.FileInput(attrs={
                'class':'form-control',
                'onchange':'LoadFile(event)'
            }),
        }

class UserForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = "__all__"
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone_number': forms.NumberInput(attrs={'class': 'form-control'})
        }
