from django import template

register=template.Library()

@register.simple_tag(name='gettotal')
      

def gettotal(cart):
    total = 0
    for item in cart.added_items.all():
        # Check if product exists before using price
        if item.product:
            total += item.quantity * item.product.price
    return total