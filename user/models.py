from django.db import models



class Customer(models.Model):
    name = models.CharField(max_length=100,blank=False,null=False)
    phone_number = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    address = models.TextField()


class Category(models.Model):
    title = models.CharField(max_length=200,blank=False,null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title

class Product(models.Model):
    title = models.CharField(max_length=250,null=False,blank=False)
    category = models.ForeignKey(Category,null=True,on_delete=models.SET_NULL)
    description = models.TextField(null=False,blank=False)
    cost = models.IntegerField(null=False,blank=False)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    image = models.ImageField(upload_to='products/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Order(models.Model):
    payment_type = models.IntegerField(null=False,blank=False)
    status = models.IntegerField(null=False,blank=False,default=1)
    address = models.TextField()
    customer = models.ForeignKey(Customer,blank=True,null=True,on_delete=models.SET_NULL)
    created_at = models.DateTimeField(auto_now_add=True)



class Order_Product(models.Model):
    count = models.IntegerField(null=False,blank=False)
    price = models.IntegerField(null=False,blank=False)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)