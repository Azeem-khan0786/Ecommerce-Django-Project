from django.db import models
from django.contrib.auth.models import User
<<<<<<< HEAD
from django.contrib.auth import get_user_model
from datetime import datetime 
from django.utils import timezone
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
from decimal import Decimal
=======

>>>>>>> 7cf5a6f0e875bf2e8586cbc2edea410a68a7abd3
# Create your models here.
Catagories_Choice=(('PNT','pents'),
                   ('ST','Shirts'),
                   ('SO','Shoes'),
                   
                   ('SA','Sarees'),
                   ('WA','Wallets'),
                     )
<<<<<<< HEAD
# field for ProfileModel 
=======
# field for CustomerModel 
>>>>>>> 7cf5a6f0e875bf2e8586cbc2edea410a68a7abd3
STATE_CHOICES=(('AP' , 'Andhra Pradesh'),
('AR' , 'Arunachal Pradesh'),
('AS' , 'Assam'),
('BR' , 'Bihar'),
('CT' , 'Chhattisgarh'),
('GA' , 'Goa'),
('GJ' , 'Gujarat'),
('HR' , 'Haryana'),
('HP' , 'Himachal Pradesh'),
('JK' , 'Jammu and Kashmir'),
('JH' , 'Jharkhand'),
('KA' , 'Karnataka'),
('KL' , 'Kerala'),
('MP' , 'Madhya Pradesh'),
('MH' , 'Maharashtra'),
('MN' , 'Manipur'),
('ML' , 'Meghalaya'),
('MZ' , 'Mizoram'),
('NL' , 'Nagaland'),
('OR' , 'Odisha'),
('PB' , 'Punjab'),
('RJ' , 'Rajasthan'),
('SK' , 'Sikkim'),
('TN' , 'Tamil Nadu'),
('TG' , 'Telangana'),
('TR' , 'Tripura'),
('UT' , 'Uttarakhand'),
('UP' , 'Uttar Pradesh'),
('WB' , 'West Bengal'),
('AN' , 'Andaman and Nicobar Islands'),
('CH' , 'Chandigarh'),
('DN' , 'Dadra and Nagar Haveli'),
('DD' , 'Daman and Diu'),
('DL' , 'Delhi'),
('LD' , 'Lakshadweep'),
('PY' , 'Puducherry'),
)

<<<<<<< HEAD
# Stock_Choices
Stock_Choices = (
    ('in_stock' ,'Available Stock'),
    ('out_stock' ,'Out of Stock'),
)
PAYMENT_CHOICES = (
    ('S','stripe'),
    ('P','paypal'),
    ('COD','Cash on Delivery'),
)
Order_status =(('Draft', 'Draft'),         # Order created from cart, no address or payment yet
    ('Pending', 'Pending'),     # Address provided, waiting for payment
    ('Confirmed', 'Confirmed'), # Paid or COD accepted
    ('Processing', 'Processing'),
    ('Shipped', 'Shipped'),
    ('Delivered', 'Delivered'),
    ('Cancelled', 'Cancelled'),
    ('Failed', 'Failed'),)

from django.db import models


class Address(models.Model):
    user = models.ForeignKey('AuthUser', models.DO_NOTHING, blank=True, null=True)
    address_type = models.CharField(max_length=255)
    address_line1 = models.CharField(max_length=255)
    address_line2 = models.CharField(max_length=255, blank=True, null=True)
    recipient_name = models.CharField(max_length=255)
    default = models.BooleanField()
    city = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=10)
    state = models.CharField(max_length=100, blank=True, null=True)
    country = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=17)
    created_at = models.DateTimeField()
    update_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'address'


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.BooleanField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.BooleanField()
    is_active = models.BooleanField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class Cart(models.Model):
    user = models.ForeignKey(AuthUser, models.DO_NOTHING, blank=True, null=True)
    created_at = models.DateTimeField()
    update_at = models.DateTimeField()
    is_ordered = models.BooleanField()
    order = models.ForeignKey('Orders', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cart'


class Cartitem(models.Model):
    cart = models.ForeignKey(Cart, models.DO_NOTHING)
    product = models.ForeignKey('Productmodel', models.DO_NOTHING)
    quantity = models.IntegerField()
    date_added = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'Cartitem'


class Category(models.Model):
    name = models.CharField(max_length=20)
    category_type = models.CharField(max_length=233, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'category'


class Orderitem(models.Model):
    order = models.ForeignKey('Orders', models.DO_NOTHING)
    product = models.ForeignKey('Productmodel', models.DO_NOTHING)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'orderitem'


class Orders(models.Model):
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    email = models.CharField(max_length=30)
    total_amount = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    shipping_address = models.ForeignKey(Address, models.DO_NOTHING, blank=True, null=True)
    billing_address = models.ForeignKey(Address, models.DO_NOTHING, related_name='orders_billing_address_set', blank=True, null=True)
    payment = models.ForeignKey('Payment', models.DO_NOTHING, blank=True, null=True)
    payment_option = models.CharField(max_length=3)
    shipping_charge = models.DecimalField(max_digits=5, decimal_places=2)
    being_delivered = models.BooleanField()
    received = models.BooleanField()
    refund_requested = models.BooleanField()
    refund_granted = models.BooleanField()
    status = models.CharField(max_length=233)
    shipping_date = models.DateTimeField()
    ordered_date = models.DateTimeField()
    ordered = models.BooleanField()

    class Meta:
        managed = False
        db_table = 'orders'


class Payment(models.Model):
    stripe_charge_id = models.CharField(max_length=50)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING, blank=True, null=True)
    amount = models.FloatField()
    timestamp = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'payment'


class Productmodel(models.Model):
    title = models.CharField(max_length=70)
    description = models.TextField()
    category = models.ForeignKey(Category, models.DO_NOTHING, blank=True, null=True)
    product_image = models.CharField(max_length=100, blank=True, null=True)
    composition = models.TextField(blank=True, null=True)
    is_stock = models.CharField(max_length=10)
    product_in_stock = models.SmallIntegerField()
    selling_price = models.FloatField()
    discount = models.FloatField()

    class Meta:
        managed = False
        db_table = 'productmodel'

    def get_products(self):
        return f'{self.title}'


class Profilemodel(models.Model):
    user = models.OneToOneField(AuthUser, models.DO_NOTHING, primary_key=True)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=254, blank=True, null=True)
    mobile = models.CharField(max_length=15)
    date_of_birth = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=10, blank=True, null=True)
    address_line1 = models.CharField(max_length=255)
    address_line2 = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=2)
    zipcode = models.CharField(max_length=10)
    country = models.CharField(max_length=100)
    profile_picture = models.CharField(max_length=100, blank=True, null=True)
    date_created = models.DateTimeField()
    date_updated = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'profilemodel'
=======
class ProductModel(models.Model):
    title=models.CharField(max_length=70)
    selling_price=models.FloatField()
    discount=models.FloatField()
    description=models.TextField(max_length=200)
    catagory = models.CharField(choices=Catagories_Choice, max_length=5,blank=True, null=True)
    product_image=models.ImageField(upload_to='proImage',blank=True,null=True)
    composition=models.TextField()

    def __str__(self):
        return f"{self.title} "
    
class CustomerModel(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=255)
    city = models.CharField(max_length=255)
    mobile = models.IntegerField()
    zipcode = models.IntegerField()
    state = models.CharField(max_length=2, choices=STATE_CHOICES)

    def __str__(self): # Here
        return self.name + " " + self.location
    class Meta:
        unique_together=('user',)

# models for add cart 
class CartItemModel(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    product=models.ForeignKey(ProductModel,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField(default=0)
    
    
    def __str__(self) -> str:
        return f'{self.quantity} * {self.product.title}'

class PaymentModel(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    amount=models.FloatField()
    razorpay_order_id=models.CharField(max_length=100,blank=True,null=True)
    razorpay_payment_status=models.CharField(max_length=100,blank=True,null=True)
    razorpay_payment_id=models.CharField(max_length=100,blank=True,null=True)
    paid=models.BinaryField()

class OrderPlacedModel(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    customer=models.ForeignKey(CustomerModel,on_delete=models.CASCADE)
    product=models.ForeignKey(ProductModel,on_delete=models.CASCADE)
    ordered_date=models.DateTimeField(auto_created=True)
    quantity=models.PositiveIntegerField(default=1)
    status=models.CharField(max_length=50,choices=STATE_CHOICES,default='Pending')
    payment=models.ForeignKey(PaymentModel,on_delete=models.CASCADE,default='')
    @property
    def total_cost(self):
        return self.quantity * self.product.discount
>>>>>>> 7cf5a6f0e875bf2e8586cbc2edea410a68a7abd3
