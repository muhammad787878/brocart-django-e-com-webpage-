from django.shortcuts import render,redirect,get_object_or_404
from .models import order,OrderedItem,Transaction
from django.contrib import messages
from products.models import product
from .models import order
from customers.models import customer
import razorpay
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt




                             
def show_cart(request):
    if not request.user.is_authenticated:
           return redirect('account')
    user = request.user
    customer = user.customer_profile
    cart = order.objects.filter(owner=customer, order_status=order.CART_STAGE).first()  # get current cart
    
    context = {
        'cart': cart
    }
    return render(request, 'cart.html', context)


def remove_item_from_cart(request,pk):
    item=OrderedItem.objects.get(pk=pk)
    if item:
        item.delete()
    return redirect('cart')    


def checkout_cart(request):
    if request.POST:
        try:
            user = request.user
            customer = user.customer_profile
            total = float(request.POST.get('total'))
            order_obj = order.objects.get(
                owner=customer,
                order_status=order.CART_STAGE
            )
            
            if order_obj:
                order_obj.order_status=order.DELIVERED_STAGE
                order_obj.total_price=total
                order_obj.save()
                status_message="your order is  processed. your item will be delivered within 2 days."
                messages.success(request,status_message)
            else:
                status_message="unable to processed. no items in cart"
                messages.error(request,status_message)
        except Exception as e:
            status_message="unable to processed. no item in cart" 
            messages.error(request,status_message)
    return redirect('cart')       
 

"""@login_required(login_url='account') """

def show_orders(request):
    user = request.user
    customer = user.customer_profile

    # Get all orders except those in the cart stage
    all_orders = order.objects.filter(owner=customer).exclude(order_status=order.CART_STAGE)
    

    # Calculate total of all orders
    

    context = {
        'orders': all_orders,
        
    }

    return render(request, 'orders.html', context)

"""@login_required(login_url='account')"""
def add_to_cart(request):
    if request.POST:
        if not request.user.is_authenticated:
           return redirect('account')
        user = request.user
        customer = user.customer_profile
        quantity = int(request.POST.get('quantity'))
        Product_id = request.POST.get('Product_id')
        
        cart_obj, created = order.objects.get_or_create(
            owner=customer,
            order_status=order.CART_STAGE
        )

        product_instance = product.objects.get(id=Product_id)  # ✅ ADD THIS LINE

        ordered_item = OrderedItem.objects.create(
            product=product_instance,  # ✅ CHANGE ONLY THIS LINE
            owner=cart_obj,
            quantity=quantity
        )
        
        """if created:
            ordered_item.quantity=quantity
            ordered_item.save()
          
        else:
            ordered_item.quantity=ordered_item.quantity+quantity
            ordered_item.save()"""
                
                

        return redirect('cart')



@csrf_exempt
def razorpay_checkout(request):
    if request.method == "POST":
        # Get the current user and customer
        user = request.user
        customer = user.customer_profile

        # Amount from form (in rupees) → convert to paise
        amount = int(float(request.POST.get('total')) * 100)  

        # Razorpay client
        client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
        payment = client.order.create({
            'amount': amount,
            'currency': 'INR',
            'payment_capture': '1'
        })

        # Get the cart order
        cart_order = order.objects.filter(owner=customer, order_status=order.CART_STAGE).first()
        if not cart_order:
    # No cart found
         messages.error(request, "Your cart is empty.")
         return redirect('cart')  # or any page
        # Update order status after payment
        cart_order.order_status = order.PLACED_STAGE
        cart_order.save()

        # Prepare context for checkout page
        context = {
            'payment': payment,
            'razorpay_key': settings.RAZORPAY_KEY_ID,
            'amount': amount 
        }
        return render(request, 'razorpay_checkout.html', context)

    # Redirect for GET requests
    return redirect('/')

@csrf_exempt
def payment_success(request):
    return render(request, 'payment_success.html')

