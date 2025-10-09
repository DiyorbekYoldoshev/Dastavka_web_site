from django.shortcuts import render,redirect
from user.models import *
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from .forms import *

def category_create(request):
    model = Category()
    form = CategoryForm(request.POST,instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('category_list')
    ctx = {
        'form':form
    }
    return render(request,'dashboard/category/form.html',ctx)

def category_edit(request,pk):
    model = Category.objects.get(pk=pk)
    form = CategoryForm(request.POST,instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('category_list')
    ctx = {
        'model':model,
        'form':form
    }
    return render(request,'dashboard/category/form.html',ctx)

def category_delete(request,pk):
    model = Category.objects.get(pk=pk)
    model.delete()
    return redirect('category_list')

def category_list(request):
    category = Category.objects.all()
    ctx={
        'category':category
    }
    return render(request,'dashboard/category/list.html',ctx)


from django import forms
from user.models import *


