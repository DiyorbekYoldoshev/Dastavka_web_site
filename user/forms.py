from django import forms
from .models import Customer,Order,Order_Product

class CustomerForm(forms.ModelForm):

     class Meta:
         model = Customer
         fields = "__all__"


class OrderFrom(forms.ModelForm):

    class Meta:
        model = Order
        fields = "__all__"

    def save(self,commit=True,*args,**kwargs):
        model = super().save(commit=False)
        model.customer = kwargs.get('customer',None)
        if commit:
            model.save()
        return model

class OrderProductFrom(forms.ModelForm):

    class Meta:
        model = Order_Product
        fields = "__all__"