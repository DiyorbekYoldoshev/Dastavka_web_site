from django.shortcuts import render,redirect
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from .forms import *
from user.models import *
import services

def login_required_decorator(funk):
    return login_required(funk,login_url='login_page')


def login_page(request):
    if request.POST:
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request=request,password=password,username=username)

        if user is not None:
            login(request, user)
            return redirect('main_dashboard')
    return render(request,'dashboard/login.html')

@login_required_decorator
def logout_page(request):
    logout(request)
    return redirect('login_page')

def main_dashboard(request):
    categories = Category.objects.all()
    products = Product.objects.all()
    customers = Customer.objects.all()
    orders = Order.objects.all()
    categories_products = []
    table_list =services.get_table()
    for category in categories:
        categories_products.append({
            'category':category.title,
            'product':len(Product.objects.filter(category_id=category.id))

        })
    ctx = {
        'counts':{
            'categories': len(categories),
            'products': len(products),
            'orders': len(orders),
            'customers': len(customers)
        }
    }
    return render(request,'dashboard/index.html',ctx)


@login_required_decorator
def category_list(request):
    categories = Category.objects.all()
    ctx = {
        'categories':categories
    }
    return render(request,'dashboard/category/list.html',ctx)

@login_required_decorator
def category_create(request):
    model = Category()
    form = CategoryForm(request.POST,instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('category_list')
    ctx = {
        'model':model,
        'form':form
    }
    return render(request,'dashboard/category/list.html',ctx)

@login_required_decorator
def category_edit(request,pk):
    model = Category.objects.get(pk=pk)
    form = CategoryForm(request.POST, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('category_list')
    ctx = {
        'model':model,
        'form':form
    }
    return render(request,'dashboard/category/list.html',ctx)

@login_required_decorator
def category_delete(request,pk):
    model = Category.objects.get(pk=pk)
    model.delete()
    return redirect('category_list')
