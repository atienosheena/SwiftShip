
from django.contrib import admin
from .models import Customer, Shipment, Notification


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone', 'date_registered')
    search_fields = ('full_name', 'email', 'phone')


@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = (
        'tracking_number',
        'sender_name',
        'receiver_name',
        'delivery_type',
        'shipping_cost',
        'status',
        'date_booked'
    )

    list_filter = ('status', 'delivery_type', 'date_booked')
    search_fields = (
        'tracking_number',
        'sender_name',
        'receiver_name',
        'sender_phone',
        'receiver_phone'
    )

    list_editable = ('status',)
@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = (
        'customer',
        'shipment',
        'message',
        'is_read',
        'date_created'
    )

    list_filter = ('is_read', 'date_created')
    search_fields = (
        'customer__full_name',
        'shipment__tracking_number',
        'message'
    )