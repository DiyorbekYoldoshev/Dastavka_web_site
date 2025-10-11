from django import forms
from user.models import *

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = "__all__"
        widgets = {
        'title': forms.TextInput(attrs={'class':'form-control'})
        }

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = "__all__"
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.TextInput(attrs={'class': 'form-control'}),
            'cost': forms.NumberInput(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'image': forms.FileInput(attrs={'class': 'form-control',
                                            'onchange':'loadFile(event)'}),
        }

# class OrderForm(forms.ModelForm):
#     model = Order
#     fields = "__all__"
#     widgets = {
#         'payment_type':forms.Select(attrs={'class':'form-control'}),
#         'status':forms.NumberInput(attrs={'class':'form-control'}),
#         'address':forms.TextInput(attrs={'class':'form-control'}),
#         'customer':forms.Select(attrs={'class':'form-control'}),
#
#     }