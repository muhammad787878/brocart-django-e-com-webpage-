from django.contrib import admin
from orders.models import order,OrderedItem,Transaction

# Register your models here.
class OrderAdmin(admin.ModelAdmin):
    list_filter=[
        "owner",
        "order_status"
    ]
    search_fields =(
        "owner",
        "id"
    )

admin.site.register(order,OrderAdmin)
admin.site.register(OrderedItem)
admin.site.register(Transaction)