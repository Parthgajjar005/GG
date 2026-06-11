from django.contrib import admin
from .models import *
# Register your models here.

# class user(admin.ModelAdmin):
#     list_display = ['id','user_name','user_email','user_phone','user_address','user_password']
#     list_filter = ['id','user_name','user_email','user_phone','user_address','user_password']
#     search_filter = ['id','user_name','user_email','user_phone','user_address','user_password']
#     # list_per_page =
# admin.site.register(user_table, user)

# class gardener(admin.ModelAdmin):
#     list_display = ['id','gardener_name','gardener_email','gardener_password','gardener_availibilitystatus','gardener_price','gardener_experience','gardener_ratings','gardener_dp']
#     list_filter = ['id','gardener_name','gardener_email','gardener_password','gardener_availibilitystatus','gardener_price','gardener_experience','gardener_ratings','gardener_dp']
#     search_filter = ['id','gardener_name','gardener_email','gardener_password','gardener_availibilitystatus','gardener_price','gardener_experience','gardener_ratings','gardener_dp']
# admin.site.register(gardener_table, gardener)

class plant(admin.ModelAdmin):
    list_display = ['id','plant_name','plant_description','plant_price','plant_stock','plant_image']
    list_filter = ['id','plant_name','plant_description','plant_price','plant_stock','plant_image']
    search_filter = ['id','plant_name','plant_description','plant_price','plant_stock','plant_image']
admin.site.register(plant_table, plant)

class service(admin.ModelAdmin):
    list_display = ['id','gardener','service_name','service_category','service_price','service_description','service_duration']
    list_filter = ['id','service_name','service_category','service_price','service_description','service_duration']
    search_filter = ['id','service_name','service_category','service_price','service_description','service_duration']
admin.site.register(service_table, service)

class order(admin.ModelAdmin):
    list_display = ['id','user_id','product_id','order_date','order_amount','order_paymentstatus']
    list_filter = ['id','user_id','product_id','order_date','order_amount','order_paymentstatus']
    search_filter = ['id','user_id','product_id','order_date','order_amount','order_paymentstatus']
admin.site.register(order_table,order)

class cart(admin.ModelAdmin):
    list_display = ['id','user_id','product_id','cart_quantity','cart_totalamount','cart_status','order_id']
    list_filter = ['id','user_id','product_id','cart_quantity','cart_totalamount','cart_status','order_id']
    search_filter = ['id','user_id','product_id','cart_quantity','cart_totalamount','cart_status','order_id']
admin.site.register(cart_table, cart)

class booking(admin.ModelAdmin):
    list_display = ['id','user_id','gardener_id','booking_date','booking_amount','booking_status','payment_method','payment_status']
    list_filter = ['id','user_id','gardener_id','booking_date','booking_amount','booking_status','payment_method','payment_status']
    search_filter = ['id','user_id','gardener_id','booking_date','booking_amount','booking_status','payment_method','payment_status']
admin.site.register(booking_table, booking)

class payment(admin.ModelAdmin):
    list_display = ['id','user_id','order_id','payment_amount','payment_date','payment_method','payment_status']
    list_filter = ['id','user_id','order_id','payment_amount','payment_date','payment_method','payment_status']
    search_filter = ['id','user_id','order_id','payment_amount','payment_date','payment_method','payment_status']
admin.site.register(payment_table, payment)





class RegistrationAdmin(admin.ModelAdmin):
    list_display = ['id', 'username', 'email', 'phone', 'password', 'user_type', 'address', 'pic', 'experience', 'skills', 'availibility']
    list_filter = ['user_type', 'experience', 'skills', 'availibility']
    search_fields = ['username', 'email', 'phone', 'user_type']

admin.site.register(registration, RegistrationAdmin)


@admin.register(productCart)
class ProductCartAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'Price', 'Quantity', 'Order_status', 'timeStamp')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('user', 'amount', 'razorpay_order_id', 'razorpay_payment_id', 'razorpay_signature','payment_mode','status','offline_reference','offline_remarks','address')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'gardener', 'get_services', 'total_price', 'razorpay_order_id', 'razorpay_payment_id','razorpay_signature', 'status', 'created_at')

    def get_services(self, obj):
        return obj.service.count()
    get_services.short_description = 'Service Count'

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('user','plant','ratings','comment','timestamp')