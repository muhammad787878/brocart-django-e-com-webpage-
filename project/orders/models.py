from django.db import models
from customers.models import customer
from products.models import product
# Create your models here.
from products.models import product


class order(models.Model):
    LIVE=1
    DELETE=0
    DELETE_CHOICES=((LIVE,'Live'),(DELETE,'Delete'))
    CART_STAGE = 'cart'
    PLACED_STAGE = 'placed'  # ✅ Add this
    SHIPPED_STAGE = 'shipped'  # optional
    DELIVERED_STAGE = 'delivered'  # optional

    STATUS_CHOICE=((CART_STAGE,'cart'),
                   (PLACED_STAGE,'placed'),
                   (SHIPPED_STAGE,'shipped'),
                   (DELIVERED_STAGE,'delivered') 
                   )
    order_status = models.CharField(max_length=20, choices=STATUS_CHOICE, default=CART_STAGE)
    
    owner=models.ForeignKey(customer,on_delete=models.SET_NULL,null=True, related_name='orders')
    total_price=models.FloatField(default=0)
    delete_status=models.IntegerField(choices=DELETE_CHOICES,default=LIVE)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    def __str__(self) -> str:
        return "Order-{}-{}".format(self.id,self.owner.user)
    
class OrderedItem(models.Model):
    product=models.ForeignKey(product,related_name='added_carts',on_delete=models.SET_NULL,null=True)
    quantity=models.IntegerField(default=1)
    owner=models.ForeignKey(order,on_delete=models.CASCADE,related_name='added_items')

class Transaction(models.Model):
    user = models.ForeignKey(customer, on_delete=models.CASCADE)
    order1 = models.ForeignKey(order, on_delete=models.SET_NULL, null=True, blank=True)
    payment_id = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Transaction-{self.payment_id}-{self.status}"



