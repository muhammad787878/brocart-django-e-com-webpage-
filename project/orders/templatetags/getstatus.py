from django import template

register = template.Library()

@register.simple_tag(name='getstatus')
def getstatus(status):
    status_array = ['confirmed', 'processed', 'delivered', 'rejected']
    try:
        return status_array[status - 1]
    except (IndexError, TypeError):
        return 'unknown'