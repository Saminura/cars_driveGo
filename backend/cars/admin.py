from django.contrib import admin
from .models import Car, Booking
@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('brand','model','year','price_per_day','body_type','is_available')
    list_filter = ('brand','body_type','transmission','is_available')
    search_fields = ('brand','model')
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('customer_name','phone','car','start_date','end_date','created_at')
    list_filter = ('start_date','created_at')
    search_fields = ('customer_name','phone','car__brand','car__model')
