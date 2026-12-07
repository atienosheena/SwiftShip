
from django.contrib import admin
from django.urls import path

from shipping.views import (
    home,
    contact,
    register,
    registration_success,
    user_login,
    user_logout,
    book_shipment,
    track_shipment,
    dashboard,
    customer_dashboard,
    customer_profile,
    all_shipments,
    edit_shipment,
    mark_notification_read,
)

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', home, name='home'),
    path('contact/', contact, name='contact'),

    path('register/', register, name='register'),
    path('registration-success/', registration_success, name='registration_success'),

    path('login/', user_login, name='user_login'),
    path('logout/', user_logout, name='user_logout'),

    path('book-shipment/', book_shipment, name='book_shipment'),
    path('track-shipment/', track_shipment, name='track_shipment'),

    path('dashboard/', dashboard, name='dashboard'),
    path('customer-dashboard/', customer_dashboard, name='customer_dashboard'),
    path('customer-profile/', customer_profile, name='customer_profile'),

    path('all-shipments/', all_shipments, name='all_shipments'),
    path('edit-shipment/<int:shipment_id>/', edit_shipment, name='edit_shipment'),

    path(
        'notification/read/<int:notification_id>/',
        mark_notification_read,
        name='mark_notification_read'
    ),
]
