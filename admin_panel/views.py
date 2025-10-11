from django.shortcuts import render,redirect
from user.models import *
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from .forms import *



def login_required_decorator(funk):
    return login_required(funk,login_url='login_page')

@login_required_decorator
def logout_page(request):
    logout(request)
    return redirect('login_page')

def login_page(request):
    if request.POST:
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request=request,username=username,password=password)
        if user is not None:
            login(request, user)
            return redirect('home_page')
    return render(request, 'dashboard/login.html')


def main_dashboard(request):
    categories = Category.objects.all()
    products = Product.objects.all()
    customers = Customer.objects.all()
    orders = Order.objects.all()

    ctx = {
        'categories':categories,
        'products':products,
        'customers':customers,
        'orders':orders,
    }
    return render(request,'dashboard/index.html',ctx)

@login_required_decorator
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


@login_required_decorator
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

@login_required_decorator
def category_delete(request,pk):
    model = Category.objects.get(pk=pk)
    model.delete()
    return redirect('category_list')

@login_required_decorator
def category_list(request):
    category = Category.objects.all()
    ctx={
        'category':category
    }
    return render(request,'dashboard/category/list.html',ctx)



@login_required_decorator
def product_create(request):
    model = Product()
    form = ProductForm(request.POST, request.FILES,instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('product_list')
    ctx = {
        'form':form
    }
    return render(request,'dashboard/product/form.html',ctx)


@login_required_decorator
def product_edit(request,pk):
    model = Product.objects.get(pk=pk)
    form = ProductForm(request.POST,request.FILES,instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('product_list')
    ctx = {
        'model':model,
        'form':form
    }
    return render(request,'dashboard/product/form.html',ctx)

@login_required_decorator
def product_delete(request,pk):
    model = Product.objects.get(pk=pk)
    model.delete()
    return redirect('product_list')

@login_required_decorator
def product_list(request):
    products = Product.objects.all()
    ctx={
        'products':products
    }
    return render(request,'dashboard/product/list.html',ctx)




