from django.contrib import admin
<<<<<<< HEAD
from Alibaba.models import (
    AuthUser,
    Profilemodel,
    Productmodel,
    Category,
    Cart,
    Cartitem,
    Payment,
    Orders,
    Orderitem,
    Address,
)


# =========================================================
# AUTH USER
# =========================================================

@admin.register(AuthUser)
class AuthUserAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'username',
        'email',
        'first_name',
        'last_name',
        'is_staff',
        'is_active',
    )

    list_filter = (
        'is_staff',
        'is_active',
        'is_superuser',
    )

    search_fields = (
        'username',
        'email',
        'first_name',
        'last_name',
    )


# =========================================================
# PROFILE
# =========================================================

@admin.register(Profilemodel)
class ProfileAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'name',
        'email',
        'mobile',
        'city',
        'state',
        'zipcode',
        'country',
    )

    search_fields = (
        'name',
        'email',
        'mobile',
        'city',
    )

    list_filter = (
        'state',
        'gender',
        'country',
    )


# =========================================================
# PRODUCT
# =========================================================

@admin.register(Productmodel)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'category',
        'selling_price',
        'discount',
        'is_stock',
        'product_in_stock',
    )

    search_fields = (
        'title',
        'description',
        'composition',
    )

    list_filter = (
        'category',
        'is_stock',
    )


# =========================================================
# CATEGORY
# =========================================================

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'category_type',
    )

    search_fields = (
        'name',
        'category_type',
    )


# =========================================================
# CART
# =========================================================

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'created_at',
        'update_at',
        'is_ordered',
        'order',
    )

    list_filter = (
        'is_ordered',
    )

    search_fields = (
        'user__username',
    )


# =========================================================
# CART ITEM
# =========================================================

@admin.register(Cartitem)
class CartitemAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'cart',
        'product',
        'quantity',
        'date_added',
    )

    search_fields = (
        'product__title',
        'cart__user__username',
    )


# =========================================================
# PAYMENT
# =========================================================

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'stripe_charge_id',
        'user',
        'amount',
        'timestamp',
    )

    search_fields = (
        'stripe_charge_id',
        'user__username',
    )


# =========================================================
# ADDRESS
# =========================================================

@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'recipient_name',
        'address_type',
        'city',
        'state',
        'postal_code',
        'country',
        'phone_number',
        'default',
    )

    search_fields = (
        'recipient_name',
        'city',
        'postal_code',
        'phone_number',
        'user__username',
    )

    list_filter = (
        'address_type',
        'state',
        'country',
        'default',
    )


# =========================================================
# ORDER ITEM
# =========================================================

@admin.register(Orderitem)
class OrderitemAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'order',
        'product',
        'quantity',
        'price',
    )

    search_fields = (
        'product__title',
        'order__email',
        'order__user__username',
    )


# =========================================================
# ORDERS
# =========================================================

@admin.register(Orders)
class OrderAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'user',
        'email',
        'total_amount',
        'payment_option',
        'status',
        'ordered_date',
        'being_delivered',
        'received',
        'ordered',
    )

    list_filter = (
        'status',
        'payment_option',
        'being_delivered',
        'received',
        'ordered',
    )

    search_fields = (
        'email',
        'user__username',
    )

    readonly_fields = (
        'ordered_date',
    )

    actions = (
        'mark_as_shipped',
        'mark_as_delivered',
        'mark_as_cancelled',
    )

    @admin.action(description='Mark selected orders as shipped')
    def mark_as_shipped(self, request, queryset):

        updated = queryset.update(
            status='Shipped',
            being_delivered=True
        )

        self.message_user(
            request,
            f'{updated} order(s) marked as shipped.'
        )

    @admin.action(description='Mark selected orders as delivered')
    def mark_as_delivered(self, request, queryset):

        updated = queryset.update(
            status='Delivered',
            received=True
        )

        self.message_user(
            request,
            f'{updated} order(s) marked as delivered.'
        )

    @admin.action(description='Cancel selected orders')
    def mark_as_cancelled(self, request, queryset):

        updated = queryset.update(
            status='Cancelled'
        )

        self.message_user(
            request,
            f'{updated} order(s) cancelled.')
=======
from .models import *

# Register your models here.
class ProductAdmin(admin.ModelAdmin):
   list_display=('id','title',"selling_price","discount","catagory","product_image")


admin.site.register(ProductModel, ProductAdmin)

class CustomerAdmin(admin.ModelAdmin):
   list_display=('user','name',
   'location',
    'city',
    'mobile',
    'zipcode',
    'state' )
   
admin.site.register(CustomerModel,CustomerAdmin)

class CartAdmin(admin.ModelAdmin):
   list_display=['product','quantity']
admin.site.register(CartItemModel,CartAdmin)   

class PaymentAdmin(admin.ModelAdmin):
   list_display=['user','amount',"razorpay_order_id",'razorpay_payment_status','paid']
admin.site.register(PaymentModel,PaymentAdmin)

class OrderAdmin(admin.ModelAdmin):
   list_display=['user','customer','product','ordered_date','quantity','status','payment']
admin.site.register(OrderPlacedModel,OrderAdmin)                   
>>>>>>> 7cf5a6f0e875bf2e8586cbc2edea410a68a7abd3
