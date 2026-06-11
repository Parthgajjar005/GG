"""myproject URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from tkinter.font import names

from django.contrib import admin
from django.urls import path
from growgreen import views

from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index), 
    path('index', views.index, name='index' ),
    path('about', views.about),
    path('contact', views.contact),
    path('service', views.service),
    path('shop', views.shop),
    path('login', views.login, name='login'),  
    path('signup', views.signup, name='signup'), 
    path('logout', views.logout, name='logout'),  
    path('verify', views.verify_login, name='verify_login'), 
    path('insert', views.insert_signup, name='insert_signup'), 
    path('single/<int:product_id>', views.single_product, name='single_product'),
    path('addservice', views.addservice, name='add_service'),
    path('manageservice', views.manageservice, name='manageservice'),
    path('delete-service/<int:service_id>/', views.delete_service, name='delete_service'),
    path('edit-service/<int:service_id>/', views.edit_service, name='edit_service'),
    path('add_to_cart', views.add_to_cart, name='add_to_cart'),
    path('ecommerce-cart', views.ecommerce_cart, name='ecommerce_cart'),
    path('removefromcart/<int:id>', views.removefromcart, name='removefromcart'),
    path('removefromcart/<int:id>', views.removefromcart, name='removefromcart'),
    path('payment-status/', views.success, name='payment_status'),
    path('offline-payment', views.offline_payment, name='offline_payment'),
    path('payment', views.payment, name='payment'),
    path('vieworder/<int:id>', views.vieworder, name='vieworder'),
    path('gardeners', views.gardeners, name='gardeners'),
    path('gardener_services/<int:gardener_id>', views.gardener_services, name='gardener_services'),
    path('pay_status', views.pay_status, name='pay_status'),
    path('booking_gardener', views.booking_gardener, name='booking_gardener'),
    path('showbooking_gardener', views.showbooking_gardener, name='showbooking_gardener'),
    path('showfeedback', views.showfeedback, name='showfeedback'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

