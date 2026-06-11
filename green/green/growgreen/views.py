from decimal import Decimal
from django.contrib import messages  
from django.shortcuts import get_object_or_404, redirect, render
from .models import *

# Create your views here.
def checksession(request):
    uid = request.session.get('login_id')

    if not uid:
        return None

    try:
        userdata = registration.objects.get(id=uid)
        is_gardner = userdata.user_type == "Gardener"


        context = {
            'userdata': userdata,
            'is_gardner': is_gardner,

        }
        return context
    except registration.DoesNotExist:
        return None

def index(request):
    context = checksession(request)
    return render(request, 'index-three.html',context)

def about(request):
    context = checksession(request)
    return render(request,'about.html',context)

def contact(request):
    context = checksession(request)
    return render(request,'contact.html',context)


def signup(request):
    return render(request, 'signup.html')

def insert_signup(request):
    if request.method == "POST":
        uname = request.POST.get("name")  
        uemail = request.POST.get("email")
        uphone = request.POST.get("phone")
        upassword = request.POST.get("password")
        uaddress = request.POST.get("address")
        urole = request.POST.get("user_type")

        if registration.objects.filter(email=uemail).exists():
            messages.error(request, "Account already exists!")  
            return render(request, "signup.html")
        else:
            reg = registration(
                    username=uname,
                    email=uemail,
                    phone=uphone,
                    password=upassword, 
                    address=uaddress,
                    user_type=urole)
            reg.save()
            messages.success(request, "Account created successfully! Please login.")  
            return redirect('/login') 

def login(request):
    return render(request,'login.html')
 

def verify_login(request):
    if request.method == "POST":
        uemail = request.POST.get("email")
        upassword = request.POST.get("password")

        try:
            user = registration.objects.get(email=uemail, password=upassword)
            request.session['login_id'] = user.id
            request.session['login_email'] = user.email
            request.session['login_role'] = user.user_type  
            request.session['login_name'] = user.username  
            request.session.save()

            messages.success(request, "Login Successful!")
            return redirect('/')
        except:
            messages.error(request, "Invalid Email or Password!")
            return render(request, 'login.html')

def logout(request):
    try:
        del request.session['login_id']
        del request.session['login_email']
        del request.session['login_role']
        del request.session['login_name']
        request.session.save()

        messages.success(request, "Logout Successful!")
        return redirect('home')  
    except:
        messages.error(request, "Invalid session!")
        return redirect('index')
    
def shop(request):
    context = checksession(request)
    all_plants = plant_table.objects.all()  # Fetch all plants from the database
    context.update({
        'plants': all_plants
    })
    return render(request, 'shop.html', context)

def single_product(request, product_id):
    context = checksession(request)
    # Fetch the product using get_object_or_404 (avoids errors if product doesn't exist)
    product = plant_table.objects.get(id=product_id) 
    # Pass product data to the template
    context.update({
        'product': product
    })
    return render(request, 'singleproduct.html', context)  # Ensure template name matches

def service(request):
    return render(request,'service.html')


def addservice(request):
    context =checksession(request)
    if request.method == 'POST':
        # Get form data
        name = request.POST.get("service_name")
        cat = request.POST.get("service_category")
        desc = request.POST.get("service_description")
        price = Decimal(request.POST.get('service_price', 0))
        duration = Decimal(request.POST.get('service_duration', 1.0))

        # Validate required fields
        if not all([name, desc, cat]):
            messages.error(request, "Please fill all required fields")
            return redirect('add_service')
            
            # Validate values
        if duration < 0.5:
            messages.error(request, "Duration must be at least 0.5 hours")
            return redirect('add_service')
                
        if price < 0:
            messages.error(request, "Price cannot be negative")
            return redirect('add_service')


        
        # Create service
        service = service_table(
            service_name=name,
               service_category= cat,
                service_description=desc,
                service_price=price,
                service_duration=duration
        )
        service.save()
        messages.success(request, "Service added successfully!")
        return redirect('manageservice')
        
    return render(request, 'addservice.html', context)


def manageservice(request):
    context = checksession(request)
    # Read all services
    uid = request.session['login_id']
    services = service_table.objects.filter(gardener=uid)
    context.update({'services': services})
    return render(request, 'manageservice.html', context)

def delete_service(request, service_id):
    if request.method == 'POST':
        try:
            # Directly delete without checking existence
            service_table.objects.filter(id=service_id).delete()
            messages.success(request, "Service deleted successfully!")
        except Exception as e:
            messages.error(request, f"Error deleting service: {str(e)}")
    return redirect('manageservice')

# UPDATE (Direct edit)
def edit_service(request, service_id):
    context =checksession(request)
    if request.method == 'POST':
        try:
            service_table.objects.filter(id=service_id).update(
                service_name=request.POST.get("service_name"),
                service_category=request.POST.get("service_category"),
                service_description=request.POST.get("service_description"),
                service_price=request.POST.get("service_price"),
                service_duration=request.POST.get("service_duration")
            )
            messages.success(request, "Service updated successfully!")
            return redirect('manageservice')
        except Exception as e:
            messages.error(request, f"Error updating service: {str(e)}")
    
    # Fetch service for editing (without get_object_or_404)
    try:
        service = service_table.objects.get(id=service_id)
    except service_table.DoesNotExist:
        messages.error(request, "Service not found!")
        return redirect('manageservice')

    context.update({'service': service})
    return render(request, 'editservice.html', context)

def add_to_cart(request):
    uid = request.session['login_id']
    if request.method == 'POST':
        pid = request.POST.get('pid')
        pprice = request.POST.get('price')
        quantity = request.POST.get('quantity')
        print(quantity)
        total = int(pprice) * int(quantity)
        print(pid)
        print(pprice)
        print(quantity)
        print(total)

        existing_item = productCart.objects.filter(user=registration(id=uid), product=pid, Order_status=0).first()

        if existing_item:
            existing_item.Quantity += int(quantity)
            existing_item.save()
            messages.success(request, 'Your Product added in cart successfully')
        else:
            productdata = productCart(user=registration(id=uid), product=plant_table(id=pid), Price=total, Quantity=quantity, Order_id=0, Order_status=0, timeStamp="")
            productdata.save()
            messages.success(request, 'Your Product added in cart successfully')

        return redirect('/ecommerce-cart')
    else:
        return redirect('ecommerce', id=pid)


from django.shortcuts import render, redirect, get_object_or_404
import razorpay
from .models import productCart, Order
from django.contrib import messages

from django.db import transaction

def ecommerce_cart(request):
    context = checksession(request)
    uid = request.session['login_id']
    cart_items = productCart.objects.filter(user__id=uid, Order_status=0)

    for item in cart_items:
        item.total_price = item.product.plant_price * item.Quantity

    total_price2 = sum(item.product.plant_price * item.Quantity for item in cart_items)
    context.update({'cartdetails': cart_items, 'total_price2': total_price2})

    if request.method == 'POST':
        # Initialize Razorpay client and create an order
        client = razorpay.Client(auth=('rzp_test_VQhEfe2NCXbbwI', '2ibreCYL78DA3kjOhobCvz0f'))
        amount = int(total_price2 * 100)  # Convert to paisa
        data = {
            "amount": amount,
            "currency": "INR",
            "receipt": f"order_{uid}",
            "payment_capture": 1
        }

        try:
            razorpay_payment = client.order.create(data=data)
            razorpay_order_id = razorpay_payment['id']

            # Use `get_or_create` to avoid duplicate orders
            with transaction.atomic():
                order, created = Order.objects.get_or_create(
                    user=registration(id=uid),
                    razorpay_order_id=razorpay_order_id,
                    defaults={'amount': total_price2},
                    payment_mode='online',
                )

            context.update({
                'razorpay_payment': {
                    'amount': amount,
                    'order_id': razorpay_order_id,
                    'key': "rzp_test_VQhEfe2NCXbbwI",
                },
            })
            return render(request, 'cart.html', context)

        except razorpay.errors.BadRequestError as e:
            messages.error(request, f'BadRequestError: {str(e)}')
            return redirect('ecommerce_cart')
        except razorpay.errors.ServerError as e:
            messages.error(request, f'ServerError: {str(e)}')
            return redirect('ecommerce_cart')
        except Exception as e:
            messages.error(request, f'An unexpected error occurred: {str(e)}')
            return redirect('ecommerce_cart')

    return render(request, 'cart.html', context)

def removefromcart(request, id):
    uid = request.session['login_id']
    products = productCart.objects.get(id=id, user=uid, Order_status=0)
    products.delete()
    return redirect('/ecommerce-cart')

from django.core.mail import send_mail
from django.shortcuts import render, redirect
import razorpay

def success(request):
    response = request.POST
    params_dict = {
        'razorpay_order_id': response['razorpay_order_id'],
        'razorpay_payment_id': response['razorpay_payment_id'],
        'razorpay_signature': response['razorpay_signature'],
    }

    client = razorpay.Client(
        auth=('rzp_test_VQhEfe2NCXbbwI', '2ibreCYL78DA3kjOhobCvz0f')
    )

    try:
        # Verify the payment signature
        client.utility.verify_payment_signature(params_dict)

        # Fetch the existing order
        order = Order.objects.get(razorpay_order_id=response['razorpay_order_id'])

        # Update the payment details
        order.razorpay_payment_id = response['razorpay_payment_id']
        order.razorpay_signature = response['razorpay_signature']
        order.status = 'Paid'
        order.save()

        # Update the cart items' status to indicate they've been paid for
        productCart.objects.filter(user=order.user, Order_status=0).update(Order_status=1, Order_id=order.id)

        # Send a confirmation email
        subject = 'Payment Successful'
        message = f"Dear {order.user.name},\n\n" \
                  f"Your payment for Order ID {order.id} has been successfully processed. Thank you for choosing us!\n\n" \
                  f"Best regards,\nYour Team"
        sender_email = 'dpoza8125@gmail.com'
        recipient_email = [order.user.email]

        send_mail(subject, message, sender_email, recipient_email, fail_silently=False)

        return render(request, 'success.html', {'status': True})

    except razorpay.errors.SignatureVerificationError:
        print("Signature verification failed.")
        return render(request, 'success.html', {'status': False})

    except Exception as e:
        print(f"Error occurred: {str(e)}")
        return render(request, 'success.html', {'status': False})

from django.shortcuts import render
from django.http import HttpResponse


def offline_payment(request):
    uid = request.session['login_id']

    if request.method == "POST":
        # Get form data
        address = request.POST.get("address")
        reference = request.POST.get("reference")
        remark = request.POST.get("remark")

        # Fetch cart items for the user
        cart_items = productCart.objects.filter(user__id=uid, Order_status=0)

        # Calculate total price
        total_price2 = sum(item.product.plant_price * item.Quantity for item in cart_items)

        # Create an offline payment order
        order = Order.objects.create(
            user=registration(id=uid),
            amount=total_price2,
            address=address,
            offline_reference=reference,
            offline_remarks=remark,
            payment_mode='offline',  # Indicating offline payment
            status='Pending',        # Payment is still pending
        )

        # Associate the cart items with this order and update their status
        cart_items.update(Order_id=order.id, Order_status=1)

        # Return a success response
        messages.success(request, "Offline payment details submitted successfully.")
        return redirect('vieworder', id=order.id)  # Redirect to view the order details

    # Handle invalid request methods
    messages.error(request, "Invalid request method.")
    return redirect('ecommerce_cart')  # Redirect to the cart or another relevant page

def payment(request):
    context = checksession(request)
    uid = request.session['login_id']
    orderdata = Order.objects.filter(user=uid)
    context.update({'orderdetails': orderdata})
    return render(request, 'order_history.html', context)

def vieworder(request, id):
    context = checksession(request)
    user_id = request.session['login_id']
    try:
        # Fetch the order
        order = Order.objects.get(id=id, user=user_id)
        orderid = order.id

        # Fetch products associated with the order
        products = productCart.objects.filter(user=user_id, Order_id=orderid, Order_status=1)

        # Add order details and products to the context
        context.update({'order': order, 'orderitems': products})
        return render(request, 'vieworder.html', context)

    except Order.DoesNotExist:
        # Handle the case where the order doesn't exist
        messages.error(request, "Order not found.")
        return redirect('ecommerce_cart')

def gardeners(request):
    context = checksession(request)
    if context is None:
        context = {}
    viewgardeners = registration.objects.filter(user_type="Gardener")
    context.update({'allgardeners':viewgardeners})
    return render(request,'allgardeners.html',context)

import razorpay
from django.shortcuts import render, redirect, get_object_or_404
from django.conf import settings
from django.contrib import messages

def gardener_services(request, gardener_id):
    context = checksession(request) or {}

    # Get logged-in user's ID from session
    uid = request.session.get('login_id')
    if not uid:
        messages.error(request, "Session expired or user not logged in.")
        return redirect("login")  # Update with your login URL name

    # Get logged-in user object
    try:
        user = registration.objects.get(id=uid)
    except registration.DoesNotExist:
        messages.error(request, "User not found. Please log in again.")
        return redirect("login")

    # Get the selected gardener object (same model: registration)
    gardener = get_object_or_404(registration, id=gardener_id, user_type='Gardener')
    services = service_table.objects.filter(gardener=gardener)

    if request.method == "POST":
        selected_service_ids = request.POST.getlist('services')
        if not selected_service_ids:
            messages.error(request, "Please select at least one service.")
            return render(request, 'viewgardener.html', {
                'gardener': gardener,
                'services': services,
            })

        # Calculate total price
        selected_services = service_table.objects.filter(id__in=selected_service_ids)
        total_price = sum(service.service_price for service in selected_services)

        # Razorpay payment setup
        client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_SECRET_KEY))
        amount = int(total_price * 100)

        data = {
            "amount": amount,
            "currency": "INR",
            "receipt": f"order_{selected_services[0].id}",
            "payment_capture": 1
        }

        try:
            razorpay_order = client.order.create(data=data)
            razorpay_order_id = razorpay_order['id']

            # Create booking
            booking = Booking.objects.create(
                user=user,
                gardener=gardener,
                total_price=total_price,
                razorpay_order_id=razorpay_order_id,
                status='pending',
            )

            booking.service.set(selected_services)

            context.update({
                'razorpay_payment': {
                    'amount': amount,
                    'order_id': razorpay_order_id,
                    'key': settings.RAZORPAY_KEY_ID,
                },
                'gardener': gardener,
                'services': selected_services,
                'total_price': total_price,
            })
            return render(request, 'viewgardener.html', context)

        except razorpay.errors.BadRequestError as e:
            messages.error(request, f'BadRequestError: {str(e)}')
        except razorpay.errors.ServerError as e:
            messages.error(request, f'ServerError: {str(e)}')
        except Exception as e:
            messages.error(request, f'An unexpected error occurred: {str(e)}')

    context.update({
        'gardener': gardener,
        'services': services,
    })
    return render(request, 'viewgardener.html', context)


def pay_status(request):
    response = request.POST
    params_dict = {
        'razorpay_order_id': response['razorpay_order_id'],
        'razorpay_payment_id': response['razorpay_payment_id'],
        'razorpay_signature': response['razorpay_signature'],
    }

    client = razorpay.Client(
        auth=('rzp_test_VQhEfe2NCXbbwI', '2ibreCYL78DA3kjOhobCvz0f')
    )

    try:
        # Verify the payment signature
        client.utility.verify_payment_signature(params_dict)

        # Get the order based on the Razorpay order ID
        order = Booking.objects.get(razorpay_order_id=response['razorpay_order_id'])

        # Update the Razorpay payment ID and signature in the order
        order.razorpay_payment_id = response['razorpay_payment_id']
        order.razorpay_signature = response['razorpay_signature']

        # Set the status to 'paid' if payment is successful
        order.status = 'paid'
        order.save()

        # Send a confirmation email
        subject = 'Payment Successful'
        message = f"Dear {order.user.name},\n\n" \
                  f"Your payment for Order ID {order.id} has been successfully processed. Thank you for choosing us!\n\n" \
                  f"Best regards,\nYour Team"
        sender_email = 'dpoza8125@gmail.com'  # Replace with your sender email address
        recipient_email = [order.user.email]

        send_mail(subject, message, sender_email, recipient_email, fail_silently=False)

        return render(request, 'success.html', {'status': True})

    except razorpay.errors.SignatureVerificationError:
        # Handle signature verification errors
        print("Signature verification failed.")
        return render(request, 'success.html', {'status': False})

    except Exception as e:
        # Handle other exceptions
        print(f"Error occurred: {str(e)}")
        return render(request, 'success.html', {'status': False})

def booking_gardener(request):
    context = checksession(request)
    uid = request.session['login_id']

    # Optimized query using select_related and prefetch_related
    paymentdata = Booking.objects.filter(user_id=uid).select_related('gardener').prefetch_related('service')

    context.update({'paymentdetails': paymentdata})

    return render(request, 'gardener_payment.html', context)


def showbooking_gardener(request):
    context = checksession(request)
    uid = request.session['login_id']

    # Get the gardener profile of the logged-in user
    gardener = get_object_or_404(registration, id=uid, user_type='Gardener')

    # Fetch all bookings for the gardener based on their services


    bookings = Booking.objects.filter(gardener=gardener).prefetch_related('service', 'user')
    # Pass the bookings data to the template
    context.update({
        'gardener': gardener,
        'bookings': bookings,
    })

    return render(request, 'showgardenerbooking.html', context)

def showfeedback(request):
    context = checksession(request)
    uid = request.session.get('login_id')  # Ensure user is logged in and has a session

    # Get all products the user has ordered (assuming an Order or ProductCart model)
    all_plants = plant_table.objects.all()
    context.update({"plantdetails": all_plants})

    if request.method == 'POST':
        order_id = request.POST.get('orders')
        ratings = request.POST.get('ratings')
        feedback_message = request.POST.get('feedback_message')


        if Feedback.objects.filter(plant=order_id).exists():
            messages.error(request, 'you have already filled feedback.')
            return redirect('/')

        else:
        # Assuming 'product' is a ForeignKey in the Feedback model pointing to Product
            review = Feedback.objects.create(
                user=registration(id=uid),
                plant=plant_table.objects.get(id=order_id),
                ratings=ratings,
                comment=feedback_message,
            )
        messages.success(request, "Review is submitted")
        return redirect('/')
    return render(request, 'feedback.html', context)