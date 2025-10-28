from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('cart',views.show_cart,name='cart'),
    path('orders',views.show_orders,name='orders'),
    path('add_to_cart',views.add_to_cart,name='add_to_cart'),
    path('remove_item/<pk>',views.remove_item_from_cart,name='remove_item'),
    path('checkout',views.checkout_cart,name='checkout'),
    path('razorpay-checkout/',views.razorpay_checkout,name='razorpay_checkout'),
    path('payment_success/',views.payment_success,name='payment_success'),
    path('razorpay-error/',views.razorpay_checkout,name='razorpay-error'),
    path('payment-failed/',views.payment_success,name='payment-failed'),
] 