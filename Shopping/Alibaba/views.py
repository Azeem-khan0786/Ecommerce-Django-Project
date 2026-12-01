<<<<<<< HEAD
from django.shortcuts import render,redirect ,get_object_or_404
from .models import *
from django.views import View
from .forms import RegistrationForm,LoginForm,ProfileForm,ChangePasswordForm
from django.contrib import messages
from django.contrib.auth import login, authenticate ,logout
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy , reverse 
from django.http import JsonResponse,HttpResponse
from .forms import CheckoutForm ,AddressForm
from paypal.standard.forms import PayPalPaymentsForm
from django.conf import settings
from django.db.models import Q
import uuid # unique user_id for duplicate user
from django.core.exceptions import ObjectDoesNotExist
from Alibaba.serializers import ProductSerializer,CategorySerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, FormParser
from decimal import Decimal

# Create your views here.
=======
from django.shortcuts import render,redirect
from .models import ProductModel,CustomerModel,CartItemModel
from django.views import View
from .forms import RegistrationForm,LoginForm,CustomerProfileForm,ChangePasswordForm
from django.contrib import messages
from django.contrib.auth import login, authenticate ,logout
import razorpay


# Create your views here.

def home(request):
    data =ProductModel.objects.all()

    return render(request,'Alibaba/home.html',{'data':data})

def aboutUs(request):
    return render(request,'Alibaba/about.html')
 
def contactUs(request):
    return render(request,'Alibaba/contact.html')
ChangePasswordForm
def displayPost(request):
    item=ProductModel.objects.all()
    return render(request,'Alibaba/displayPost.html',{'item':item})

class CatagoryView(View):
    def get(self,request,val):
        productlist=ProductModel.objects.filter(catagory=val)
        print(productlist)
        # title=ProductModel.objects.filter(catagory=val).values("title")
        data=ProductModel.objects.filter(catagory=val).values('title')
        # print(data.title)

        return render(request,"Alibaba/catagory.html",locals())
    
class ProductView(View):
    def get(self,request,pk):
        data=ProductModel.objects.get(id=pk)
        return render(request,'Alibaba/productDetail.html',locals())    

>>>>>>> 7cf5a6f0e875bf2e8586cbc2edea410a68a7abd3
class RegistrationView(View):
    def get(self,request):
        form=RegistrationForm()
        return render(request,"Alibaba/registration.html",context={"register_form":form})
    def post(self,request):
        form=RegistrationForm(request.POST)
        if form.is_valid():
<<<<<<< HEAD
            user=form.save()
            login(request,user)  # if login automatically after registration
            messages.success(request,'Registration has been completed!!!!!!!!!!')
            return redirect('home')
        else:
            messages.warning(request, "Data was not inserted")
        return render(request,"Alibaba/registration.html",context={"register_form":form})
            
def get_profile(request):
    profile = Profilemodel.objects.get(user=request.user)
    return render(request,'Alibaba/profile.html',context={"profile":profile})

def update_profile(request):
        profile = Profilemodel.objects.get(user= request.user)
        if request.method=='POST':
            form=ProfileForm(request.POST,request.FILES,instance = profile)
            if form.is_valid():
                form.save()
                return redirect('profile')
        else:
            form = ProfileForm(instance=profile)
        return render(request,'Alibaba/updateprofile.html',context={"form":form,"message":messages})

def home(request):
    products =Productmodel.objects.all()
    
    categories = Category.objects.all()
    Category_id=request.GET.get('category')
    print(Category_id)
    if Category_id:
        selected_category = Category.objects.get(id =Category_id)
        products = Productmodel.get_products_by_category(Category_id)
        if not products.exists():
            messages.info(request, f"No products found for category: {selected_category.name}")  
        
    else:
        products = Productmodel.objects.all()
             
    # filter by price
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if max_price and min_price:
       products = products.filter(selling_price__gte=min_price,selling_price__lte=max_price)

    # Filter by availability (example)
    available = request.GET.get('available')
    if available == 'true':
        products = products.filter(product_in_stock__gt=0)
    elif available == 'false':
            products = products.filter(product_in_stock=0)

    data={
        'products': products,
        'categories': categories,

    }

    return render(request,'Alibaba/home.html', data )


# # ChangePasswordForm
# def displayPost(request):
#     item=Productmodel.objects.all()
#     return render(request,'Alibaba/displayPost.html',{'item':item})

class CategoryView(View):
    def get(self,request,val):
        productlist=Productmodel.objects.filter(category=val)
        print(productlist)
        # title=Productmodel.objects.filter(category=val).values("title")
        data=Productmodel.objects.filter(category=val).values('title')
        # print(data.title)
        return render(request,"Alibaba/category.html",locals())
    # create post 
    def post(self,request):
        pass
class ProductDetail(View):
    def get(self,request,pk):
        data = get_object_or_404(Productmodel,pk=pk)
        # if data.not_in_stock:

        return render(request,'Alibaba/productDetail.html',{'data':data}) 

class CategoryView(APIView):
    def get(self,request):
        category_details = Category.objects.all()
        serializer = CategorySerializer(category_details,many = True)
        return Response(serializer.data)    
    def post(self,request):
        serializer = CategorySerializer(data = request.data,many =True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    


class makeOrders(View):
    def get(self,request):
        Orderss = Orderss.objects.filter(user=request.user)
        return render(request,'Alibaba/OrdersPage.html',context={'Orderss':Orderss})

=======
            form.save()
            messages.success(request,'Registration has been completed!!!!!!!!!!')
        else:
            messages.warning(request, "Data was not inserted")
        return render(request,"Alibaba/registration.html",context={"register_form":form})
        
class LoginView(View):
    def get(self, request):
        form = LoginForm()
        messages = ''  # Initialize messages (if needed)
        return render(request, 'Alibaba/login.html', context={'login_form': form, 'messages': messages})

    def post(self, request):
        form = LoginForm(request.POST)
         # Initialize messages (if needed)

        if form.is_valid():
            user = authenticate(username=form.cleaned_data['username'], password=form.cleaned_data['password'])
            if user is not None:
                login(request, user)
                messages.success(request,f'Hello {user.username}! You have been logged in')
                return redirect('home')  # Redirect to home page upon successful login
            else:
                messages.warning(request,'Login Failed!')
            
        else:
            # Form is invalid, re-render the login page with form and error messages
            return render(request, 'Alibaba/login.html', context={"login_form": form, 'messages': messages})

        # Ensure a response is returned in all scenarios
        return render(request, 'Alibaba/login.html', context={"login_form": form, 'messages': messages})          
class ProfileView(View):
    def get(self,request):
        messages=''
        form=CustomerProfileForm()
        return render(request,'Alibaba/profile.html',context={"profile_form":form,"message":messages})
    def post(self,request):
        if request.method=='POST':
            form=CustomerProfileForm(request.POST)
            if form.is_valid():
                user=request.user
                name=form.cleaned_data['name']
                location=form.cleaned_data['location']
                city=form.cleaned_data['city']
                mobile=form.cleaned_data['mobile']
                state=form.cleaned_data['state']
                zipcode=form.cleaned_data['zipcode']
                data=CustomerModel(user=user,name=name,location=location,city=city,mobile=mobile,state=state,zipcode=zipcode)

                data.save()
                print(data)
                messages.success(request,'Profile created sucessfully!!')
            else:
                messages.warning(request,'Profile cannot create ')
            return render(request,'Alibaba/profile.html',context={"profile_form":form,"message":messages})

def address(request):
    add=CustomerModel.objects.filter(user=request.user)
    print(add)
    return render(request,'Alibaba/address.html',context={'add':add})
>>>>>>> 7cf5a6f0e875bf2e8586cbc2edea410a68a7abd3
def logout_request(request):
    logout(request)
    messages.info(request,'You have been logged Out!!!')
    return redirect('home')    
class UpdateProfile(View):
    def get(self,request,pk):
<<<<<<< HEAD
        add=Profilemodel.objects.get(user=pk)
        form=ProfileForm(instance=add)
        print(form)
        return render(request,'Alibaba/updateprofile.html',locals())
    def post(self,request,pk):
        form=ProfileForm(request.POST)
        print('get Form Herer',form)
        if form.is_valid():
            add=Profilemodel.objects.get(user_id=pk)
=======
        add=CustomerModel.objects.get(user=pk)
        form=CustomerProfileForm(instance=add)
        print(form)
        return render(request,'Alibaba/updateprofile.html',locals())
    def post(self,request,pk):
        form=CustomerProfileForm(request.POST)
        print('get Form Herer',form)
        if form.is_valid():
            add=CustomerModel.objects.get(user_id=pk)
>>>>>>> 7cf5a6f0e875bf2e8586cbc2edea410a68a7abd3
            add.name=form.cleaned_data['name']
            add.location=form.cleaned_data['location']
            add.city=form.cleaned_data['city']
            add.mobile=form.cleaned_data['mobile']
            add.zipcode=form.cleaned_data['zipcode']
            add.state=form.cleaned_data['state']
            add.save()
            print(add)
            messages.success(request,'Profile updated successfully!')
            return redirect('address')
        else:
            messages.warning('Enter data is not valid')    
        return render(request,'Alibaba/updateprofile.html',locals())    

        # print(add)

# Password change View
class ChangePasswordView(View):
    def get(self,request):
        form=ChangePasswordForm(request.user)
        return render(request,'Alibaba/changePassword.html',context={'form':form})    
    def post(self,request):
        form=ChangePasswordForm(request.user,request.POST)
        print(form)
        if form.is_valid():
            new_password1=form.cleaned_data['new_password1']
            form.save()
            messages.success(request,'Password Change Successfully')
            redirect ('home')
        else:
            messages.warning(request,'Password  incorrect!')
        return render(request,'Alibaba/changePassword.html',locals())

<<<<<<< HEAD
@login_required(login_url=reverse_lazy('login'))
def add_cart(request, product_id):
    # firstly create cart then add items into cart as Cartitem
    cart , created = Cart.objects.get_or_create(user = request.user,is_Ordersed = False)
    product = Productmodel.objects.get(id=product_id)
    cart_item, created = Cartitem.objects.get_or_create(cart=cart,product=product)
    if not created :
        cart_item.quantity += 1
        cart_item.save()
    return redirect('viewcart')

def view_cart(request):
    try:
        cart = Cart.objects.get(user=request.user, is_Ordersed=False)
        cart_item = Cartitem.objects.filter(cart=cart)
        
        # Handle plus/minus directly here
        if request.method == 'POST':
            item_id  = request.POST.get('item_id')
            action = request.POST.get('action')
            
            cart_item = get_object_or_404(Cartitem,id = item_id,cart=cart)
            if action == 'plus':
                cart_item.quantity +=1
            elif action == 'minus' and cart_item.quantity>1:
                cart_item.quantity -=1
            cart_item.save()
            return redirect('viewcart') 
        amount = 0
        for item in cart_item:
            value = item.product.selling_price * item.quantity
            amount += value

        count = len(cart_item)
        total_amount = amount + 40

    except Cart.DoesNotExist:
        cart = None
        cart_item = []
        amount = 0
        count = 0
        total_amount = 0

    return render(request, 'Alibaba/cart.html', {
        'cart': cart,
        'cart_item': cart_item,
        'amount': amount,
        'count': count,
        'total_amount': total_amount
    })


# A Orderitem when goto checkout from Cartitems
# def add_Orderitem(request):
#     # check if user already has a pending Orders
#     existing_Orders = Orders.objects.filter(user= request.user,status = 'pending').first()

#     if existing_Orders:
#         return redirect('checkout',Orders_id = existing_Orders.id)
    
#     cart_item =Cartitem.objects.filter(user=request.user)
#     if not cart_item.exists():
#         return redirect('viewcart') # not item iincard 
#     #  firstly create an Orders
#     Orders =Orders.objects.create(
#         user=request.user,
#         status ='pending'
#     )
#     for  item in cart_item:
#             Orders_item =Orderitem.objects.create(
#             Orders=Orders,
#             product = item.product,
#             quantity = item.quantity,
#             price = item.product.selling_price
#              )
#     print('Orders_id',Orders.id)        
#             # Orders_item.save()
#     return render(request,'Alibaba/checkout.html',{'Orders_id':Orders.id,'Orders_item':Orders_item})
    
class Checkout(View): 
    def get(self, *args, **kwargs):
               
            Orders= convert_cart_to_Orders(self.request)
            address_id =self.request.session.get('selected_address_id') 
            if address_id:
                print('address_id ' , address_id)
                shipping_address = Address.objects.filter(id=address_id,user=self.request.user).first()
            else:
                shipping_address = Address.objects.filter(user=self.request.user).first()
            
            # shipping_address = Address.objects.filter(user=self.request.user, address_type='shipping')
            billing_address = Address.objects.filter(user=self.request.user,address_type = 'billing').first()
            
            # redirect if no shipping address exists
            if not shipping_address:
                messages.error(self.request,'Please add or select shipping address for further procesing')
                return redirect('address')
            # print('Orders',Orders)
            form = CheckoutForm()
            context = {
                'form': form,
                'Orders': Orders,
                'shipping_address': shipping_address,
                'billing_address': billing_address,
            }
            return render(self.request, "Alibaba/checkout.html", context)

        # except ObjectDoesNotExist:
        #     messages.info(self.request, "You do not have an active Orders")
        #     return redirect("viewcart")

    def post(self, *args, **kwargs):
        form = CheckoutForm(self.request.POST or None)
        try:
            Orders = Orders.objects.filter(user=self.request.user, Ordersed=False).first()
            print(self.request.POST)
            if form.is_valid():
                payment_option = form.cleaned_data.get('payment_option')
                # Retrieve selected shipping address from session
                address_id =self.request.session.get('selected_address_id') 
                if address_id:
                    shipping_address = Address.objects.get(id=address_id, user=self.request.user)
                else:
                    shipping_address = Address.objects.filter(user=self.request.user).first()
                if not shipping_address:
                    messages.error(self.request,'Please select a shipping address.')
                    return redirect('checkout')
                
                Orders.shipping_address = shipping_address
                # add redirect to the selected payment option
                if payment_option == 'S':
                    return redirect('payment_view', payment_option='stripe')
                elif payment_option == 'P':
                    Orders.status ='Pending'
                    Orders.payment_option='P'
                    # Orders.save()
                    # return redirect('payment_view', payment_option='paypal')
                elif payment_option == 'COD':
                    Orders.status = 'Confirmed'
                    Orders.payment_option='COD'
                    Orders.Ordersed = True
                    # Orders.save()
                    # return redirect('get_Orders')
                else:
                    messages.warning(
                        self.request, "Invalid payment option select")
                    return redirect('checkout')
                Orders.save()
                print(f"DEBUG: Orders status saved as {Orders.status}")  # Verify

            # Redirect based on payment
            if payment_option == 'P':
                return redirect('payment_view', payment_option='paypal')
            elif payment_option == 'COD':
                return redirect('get_Orders')

        except ObjectDoesNotExist:
            messages.error(self.request, "You do not have an active Orders")
            return redirect("Orders-summary")
        return render(self.request,'Alibaba/payment.html',
                      {'form':form,'Orders':Orders,
                    #    'shipping_address':shipping_address
                                                           })    

def convert_cart_to_Orders(request):
    cart = Cart.objects.filter(user=request.user, is_Ordersed=False).first()

    if not cart:
        # Return the latest unplaced Orders if cart is already used
        existing_Orders = Orders.objects.filter(user=request.user, Ordersed=False).first()
        if existing_Orders:
            return existing_Orders
        raise ValueError("No active cart or existing Orders.")

    if cart.is_Ordersed:
        if cart.Orders:
            return cart.Orders
        raise ValueError('Cart already Ordersed')

    cart_items = cart.cart_items.all()  # ✅ this was missing

    if not cart_items.exists():
        raise ValueError('Cannot Orders with an empty cart')

    # Calculate total (optional, not stored here)
    Orders_total = sum(Cartitem.product.selling_price * Cartitem.quantity for Cartitem in cart_items)
    shipping_charge = Decimal('5.00')

    # Create Orders
    Orders = Orders.objects.create(
        user=request.user,
        total_amount= Decimal(str(Orders_total)) + shipping_charge,
        Ordersed=False
    )
    # Create Orders items
    for cart_item in cart_items:
        Orderitem.objects.create(
            Orders=Orders,
            product=cart_item.product,
            quantity=cart_item.quantity,
            price=cart_item.product.selling_price
        )
    # Optional: delete cart items after moving to Orders

    cart.cart_items.all().delete()
    cart.is_Ordersed = True
    cart.Orders = Orders
    cart.save()
    return Orders

class OrdersStatusView(View):
    def get(self,request):
            Orders = Orders.objects.filter(user=self.request.user).latest('Ordersed_date')
            # Status mapping for templates
            status_info = {
                'P': {  # PayPal statuses
                    'pending': 'Waiting for payment confirmation',
                    'processing': 'Payment received, preparing Orders',
                    'completed': 'Orders fulfilled',
                    'failed': 'Payment failed',
                    'refunded': 'Refund processed'
                },
                'COD': {  # COD statuses
                    'confirmed': 'Orders confirmed',
                    'shipped': 'On the way',
                    'delivered': 'Delivered - Please pay the delivery agent',
                    'completed': 'Orders complete',
                    'returned': 'Items returned'
                }
            }
            context ={'Orders':Orders,
                    'status_message': status_info[Orders.payment_option].get(Orders.status, ''),
                     'next_step' : self.get_next_step(Orders)
                    }

            return render(request,'Alibaba/Ordersstatus.html',context)
    def get_next_step(self,Orders):
        if Orders.payment_option == 'P' and Orders.status =='Pending':
            return "Confirmed your paypal payment for proceed!"
        elif Orders.payment_option == 'COD' and Orders.status == 'Confirmed':
            return 'We are shipping your Orders'

# Payment method using paypal
class PaymentView(View):
    # get payment page with uncomplete Orders of logged_in user
    def get(self, request, payment_option):
        try:
            Orders = Orders.objects.filter(user=request.user, Ordersed=False).first()
        except Orders.DoesNotExist:
            messages.error(request, "No active Orders found.")
            return redirect('cart')  # or wherever appropriate
        
        host = request.get_host()
        invoice_id = str(uuid.uuid4())  # unique invoice

        paypal_dict = {
            'business': settings.PAYPAL_RECEIVER_EMAIL,
            'amount':  "%.2f" % Orders.total_amount_of_Orders(),  # Ensure this method returns Decimal
            'item_name': f"Orders #{Orders.id}",
            'invoice': str(uuid.uuid4()),
            'currency_code': 'USD',
            'notify_url': f"http://{host}{reverse('paypal-ipn')}",
            'return_url': f"http://{host}{reverse('payment_success')}",
            'cancel_return': f"http://{host}{reverse('payment_failed')}",
        }

        paypal_form = PayPalPaymentsForm(initial=paypal_dict)
        if Orders.shipping_address:
            context = {
                'Orders': Orders,
                'payment_option': payment_option,
                'paypal_form': paypal_form
            }
            return render(request, 'Alibaba/payment.html', context)
        else:
            messages.warning(request, "Your Orders doesn't have a shipping address.")
            return redirect('checkout')
        
def remove_from_cart(request, item_id):
    user=request.user
    cart_item = Cartitem.objects.get(id=item_id,user=user)
=======
 
def add_cart(request, product_id):
    product = ProductModel.objects.get(id=product_id)
    cart_item, created = CartItemModel.objects.get_or_create(product=product,user=request.user)
    cart_item.quantity += 1
    # print(cart_item.quantity)
    cart_item.save()
    return redirect('viewcart')

def view_cart(request):
    cart_item = CartItemModel.objects.filter(user=request.user)
    amount = 0
    
    for item in cart_item:
        value = item.product.selling_price * item.quantity
        amount += value
    count=len(cart_item)
    total_amount = amount + 40
    
    return render(request, 'Alibaba/cart.html',locals())
    
class Checkout(View):
    def get(self,request):
        cart_item=CartItemModel.objects.filter(user=request.user)
        add=CustomerModel.objects.filter(user=request.user)
        # client = razorpay.Client(auth=("YOUR_ID", "YOUR_SECRET"))
        # data = { "amount": 500, "currency": "INR", "receipt": "order_rcptid_11" }
        # payment = client.order.create(data=data)
        return render(request,'Alibaba/checkout.html',locals())

def remove_from_cart(request, item_id):
    user=request.user
    cart_item = CartItemModel.objects.get(id=item_id,user=user)
>>>>>>> 7cf5a6f0e875bf2e8586cbc2edea410a68a7abd3
    cart_item.delete()
    return redirect('viewcart')

def product_search(request):
<<<<<<< HEAD

    query = request.GET.get('search', '')  # Get the search query
    if query:
        products = Productmodel.objects.filter(
        Q(title__icontains=query) |
        Q(category__name__icontains=query) |
        Q(description__icontains=query)
    )  # Or any field you want to search
    else:
        products = Productmodel.objects.all()
    context = { 
        'products': products,
        'search': query,  # Pass the query back to template
    }    
    return render(request, 'Alibaba/search.html',context)

def payment_success(request):
    Orders=Orders.objects.get(user=request.user,Ordersed =False)
    Orders.Ordersed = True
    Orders.save()
    return render(request,'Alibaba/payment_success.html',locals())
def payment_failed(request):
    return render(request, 'Alibaba/payment_failed.html')



class AddressView(View):
    def get(self, request):
        form = AddressForm()
        shipping_address = Address.objects.filter(
        user=request.user,
        address_type='shipping'  # Note: use the actual value stored in your DB
         )
        
        billing_address = Address.objects.filter(user=request.user,address_type = 'billing').first()
        return render(request, 'Alibaba/address.html', context={'form': form, 'shipping_address': shipping_address,'billing_address':billing_address})
    
    def post(self, request):
        form = AddressForm(request.POST)
        if form.is_valid():
            address = form.save(commit=False)
            address.user = request.user
            address.save()
            return redirect('address')  # make sure this URL name exists
        shipping_addresses = Address.objects.filter(
            user=request.user,
            address_type='shipping'
        )
        billing_address = Address.objects.filter(
            user=request.user,
            address_type='billing'
        ).first()

        return render(request, 'Alibaba/address.html', context={
            'form': form,
            'shipping_addresses': shipping_addresses,
            'billing_address': billing_address
        })
        

# select Address for checkout    
class SelectAddress(View):
    def post(self,request):
        selected_address_id =request.POST.get('shipping_address')   
        print('selected_address_id',selected_address_id)
        if selected_address_id:
            address = get_object_or_404(Address,id=selected_address_id,user=request.user) 
            request.session['selected_address_id']=address.id
            return redirect('checkout')
        return redirect('address')

def productJson(request):    
    pass

def aboutUs(request):
    return render(request,'Alibaba/about.html')
 
def contactUs(request):
    return render(request,'Alibaba/contact.html')
=======
    products = ProductModel.objects.all()
    category = request.GET.get('catagory')  # Use 'category' instead of 'catagory' for consistency
    if category:
        products = products.filter(category=category)  # Assuming 'category' is a field in your ProductModel

    return render(request, 'Alibaba/search.html', {'products': products, 'category': category})
>>>>>>> 7cf5a6f0e875bf2e8586cbc2edea410a68a7abd3
