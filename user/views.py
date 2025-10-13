from email.policy import default

from django.shortcuts import render,redirect
from .forms import *
from .models import *
from django.http import JsonResponse
from .services import *
from main.settings import MEDIA_ROOT
import json


def home_page(request):
    if request.GET:
        product =get_product_by_id(request.GET.get('product_id',0))
        return JsonResponse(product)

def order_page(request):
    if request.GET:
        user = get_user_by_phone(request.GET.get('phone_number',0))
        return JsonResponse(user)

def index(request):
    categories = Category.objects.all()
    products = Product.objects.all()
    orders = []
    order_list = request.COOKIES.get('orders')
    total_price = request.COOKIES.get('total_price',0)
    print(order_list)
    print(total_price)
    if order_list:
        for key, val in json.loads(order_list).items():
            orders.append({
                'product':Product.objects.get(pk=int(key)),
                'count':val
            })
    ctx = {
        'categories':categories,
        'products':products,
        'orders':orders,
        'total_price':total_price,
        'MEDIA_ROOT':MEDIA_ROOT,
    }
    response = render(request,'food/index.html',ctx)
    response.set_cookie('new cookie','Hello')
    return response

def main_order(request):
    model = Customer()
    if request.POST:
        try:
            model = Customer.objects.get(phone_number=request.POST.get('phone_number',''))

        except:
            model = Customer()
        form = CustomerForm(request.POST,instance=model)
        if form.is_valid():
            customer = form.save()
            formOrder = OrderFrom(request.POST or None,instance=Order())
            if formOrder.is_valid():
                order = formOrder.save(customer=customer)
                print('Order:',order)
                order_list = request.COOKIES.get('orders')

                for key,value in json.loads(order_list).items():
                    product = get_product_by_id(int(key))

                    counts = value
                    order_product = Order_Product(
                        counts=counts,
                        price=product['price'],
                        product_id=product['id'],
                        order_id = order.id
                    )
                    order_product.save()
                return redirect('index')
            else:
                print(formOrder.errors)
        else:
            print(form.errors)
    categories = Category.objects.all()
    products = Product.objects.all()
    orders = []
    orders_list = request.COOKIES.get('orders')
    total_price = request.COOKIES.get('total_price')
    if orders_list:
        for key,value in json.loads(orders_list).items():
            orders.append({
                'product':Product.objects.get(pk=int(key)),
                'count':value
            })

    ctx = {
        'categories':categories,
        'products':products,
        'orders':orders,
        'total_price':total_price,
        'MEDIA_ROOT':MEDIA_ROOT
    }
    response = render(request,'food/order.html',ctx)
    response.set_cookie('greeting','hello')
    return response
