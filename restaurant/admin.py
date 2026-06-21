 
# Register your models here.
from django.contrib import admin
from .models import *

admin.site.register(MenuItem)
admin.site.register(RestaurantTable)
admin.site.register(Reservation)
admin.site.register(Inventory)
admin.site.register(Order)
admin.site.register(OrderItem)