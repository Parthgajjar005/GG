from django.db import models
from django.utils import timezone
from django.utils.safestring import mark_safe
# Create your models here.
STATUS =[
    ("Pending","Pending"),
    ("Done","Done")
]

PAYMENT =[
    ("Online/UPI/Paytm","Online/UPI/Paytm"),
    ("Cash on Delivery","Cash on Delivery"),
    ("Credit card/Debit card","Credit card/Debit card")   
]

BOOKING =[
    ("Available","Available"),
    ("Not Available","Not AVailable")
]

USER_TYPES = [
    ("User","User"),
    ("Gardener","Gardener")
]

CATEGORY_CHOICES = [
        ('gardening', 'Gardening'),
        ('landscaping', 'Landscaping'),
        ('plant_care', 'Plant Care'),
        ('consultation', 'Consultation'),
        ('other', 'Other'),
    ]

# class user_table(models.Model):
#     user_name = models.CharField(max_length=100)
#     user_email = models.EmailField()
#     user_phone = models.BigIntegerField()
#     user_address = models.TextField()
#     user_password = models.CharField(max_length=15)

# class gardener_table(models.Model):
#     gardener_name = models.CharField(max_length=100)
#     gardener_email = models.EmailField()
#     gardener_password = models.CharField(max_length=15)
#     gardener_availibilitystatus = models.CharField(max_length=20, choices=BOOKING)
#     gardener_price = models.IntegerField()
#     gardener_experience = models.FloatField()
#     gardener_ratings = models.IntegerField()
#     gardener_dp = models.ImageField(upload_to="dp")

class registration(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.BigIntegerField(blank=True, null= True)
    password = models.CharField(max_length=10)
    user_type = models.CharField(max_length=10, choices=USER_TYPES)
    address = models.TextField(blank=True, null= True)
    # Gardener-specific field
    gardener_photo = models.ImageField(upload_to='gardener_photo/', blank=True, null=True)
    experience = models.IntegerField(blank=True, null=True)
    skills = models.TextField(blank=True, null= True)
    availibility = models.TextField(blank=True, null= True)


    def __str__(self):
        return self.username

    def pic(self):
        if self.gardener_photo:
            return mark_safe('<img src="{}" width="100">'.format(self.gardener_photo.url))
        else:
            return "No photo"

    pic.allow_tags = True
class plant_table(models.Model):
    plant_name = models.CharField(max_length=50)
    plant_description = models.TextField()
    plant_price = models.IntegerField()
    plant_stock = models.CharField(max_length=20, choices=BOOKING)
    plant_image = models.ImageField(upload_to='plant_image', blank=True, null=True)

    def __str__(self):
        return self.plant_name
class productCart(models.Model):
    user = models.ForeignKey(registration, on_delete=models.CASCADE)
    product = models.ForeignKey(plant_table, on_delete=models.CASCADE)
    Price = models.IntegerField(default=100)
    Quantity = models.IntegerField()
    Order_id = models.IntegerField(default=0)
    Order_status = models.IntegerField(default=0)
    timeStamp = models.DateTimeField(auto_now=True, editable=False)

    def __str__(self):
        return f"{self.user.username} - {self.product.plant_name}"

class Order(models.Model):
    PAYMENT_MODE_CHOICES = [
        ('online', 'Online Payment'),
        ('offline', 'Offline Payment'),
    ]

    PAYMENT_STATUS = (
        ("Pending", "Pending"),
        ("Paid", "Paid"),
        ("Failed", "Failed"),
    )

    user = models.ForeignKey(registration, on_delete=models.CASCADE)
    amount = models.FloatField()  # Store the total order amount
    razorpay_order_id = models.CharField(max_length=255, blank=True, null=True)
    razorpay_payment_id = models.CharField(max_length=255, blank=True, null=True)
    razorpay_signature = models.CharField(max_length=255, blank=True, null=True)
    payment_mode = models.CharField(max_length=10, choices=PAYMENT_MODE_CHOICES)  # Payment mode
    status = models.CharField(max_length=20, choices=PAYMENT_STATUS, default="Pending")
    offline_reference = models.CharField(max_length=255, blank=True, null=True)  # Reference number for offline payment
    offline_remarks = models.TextField(blank=True, null=True)  # Optional remarks for offline payments
    address = models.TextField(blank=True, null=True)  # Optional remarks for offline payments
    timestamp = models.DateTimeField(default=timezone.now)


    def get_total_amount(self):
        return self.amount

class service_table(models.Model):
    gardener = models.ForeignKey('registration', on_delete=models.CASCADE, limit_choices_to={'user_type': 'Gardener'}, default='', null=True, blank=True)
    service_name = models.CharField(max_length=50)
    service_category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='gardening')
    service_price = models.IntegerField()
    service_description = models.TextField()
    service_duration = models.CharField(max_length=25)

    def __str__(self):
        return self.service_name

# product_id,order_status, quanityt
# cart- user id, product_id, quantyt, totalanoutn, order id, cart_status
class order_table(models.Model):
    user_id = models.ForeignKey(registration, on_delete=models.CASCADE)
    product_id = models.ForeignKey(plant_table, on_delete=models.CASCADE)
    order_date = models.DateTimeField(auto_now_add=True)
    order_amount = models.IntegerField()
    order_paymentstatus = models.CharField(max_length=25, choices=PAYMENT)

class cart_table(models.Model):
    user_id = models.ForeignKey(registration, on_delete=models.CASCADE)
    product_id = models.ForeignKey(plant_table, on_delete=models.CASCADE)
    cart_quantity = models.IntegerField()
    cart_totalamount = models.IntegerField()
    cart_status = models.CharField(max_length=25, choices=BOOKING)
    order_id = models.ForeignKey(order_table, on_delete=models.CASCADE)


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('canceled', 'Canceled'),
        ('paid', 'Paid'),
        ('not paid', 'Not Paid'),
    ]
    user = models.ForeignKey(registration, on_delete=models.CASCADE, related_name='allusers', null=True, blank=True)
    gardener = models.ForeignKey(registration, on_delete=models.CASCADE, related_name='allgardner',null=True, blank=True)
    service = models.ManyToManyField(service_table, blank=True, help_text="select any services.")
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    razorpay_order_id = models.CharField(max_length=255, blank=True, null=True)
    razorpay_payment_id = models.CharField(max_length=255, blank=True, null=True)
    razorpay_signature = models.CharField(max_length=255, blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}"

class booking_table(models.Model):
    user_id = models.ForeignKey(registration, on_delete=models.CASCADE)
    gardener_id = models.ForeignKey(service_table, on_delete=models.CASCADE)
    booking_date = models.DateTimeField(auto_now_add=True)
    booking_amount = models.IntegerField()
    booking_status = models.CharField(max_length=20, choices=BOOKING)
    payment_method = models.CharField(max_length=25, choices=PAYMENT)
    payment_status = models.CharField(max_length=10, choices=STATUS)


class payment_table(models.Model):
    user_id = models.ForeignKey(registration, on_delete=models.CASCADE)
    order_id = models.ForeignKey(order_table, on_delete=models.CASCADE)
    payment_amount = models.IntegerField()
    payment_date = models.DateTimeField(auto_now_add=True)
    payment_method = models.CharField(max_length=25, choices=PAYMENT)
    payment_status = models.CharField(max_length=10, choices=STATUS)

class Feedback(models.Model):
    user = models.ForeignKey('registration', on_delete=models.CASCADE, default="")
    plant = models.ForeignKey('plant_table', on_delete=models.CASCADE, null=True, blank=True, default='')
    ratings = models.IntegerField()
    comment = models.CharField(max_length=300, default="")
    timestamp = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Feedback from {self.user.username}"



