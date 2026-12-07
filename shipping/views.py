
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q
from django.core.mail import send_mail

from .forms import CustomerForm, ShipmentForm, ShipmentEditForm, CustomerProfileForm
from .models import Shipment, Customer, Notification
from .sms import send_sms

def home(request):
    return render(request, 'home.html')


def register(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('registration_success')
    else:
        form = CustomerForm()

    return render(request, 'register.html', {'form': form})


def registration_success(request):
    return render(request, 'registration_success.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)

            if user.is_staff:
                return redirect('dashboard')
            else:
                return redirect('customer_dashboard')

        return render(request, 'login.html', {
            'error': 'Invalid username or password.'
        })

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('home')


@login_required
def book_shipment(request):
    if request.method == 'POST':
        form = ShipmentForm(request.POST)

        if form.is_valid():
            shipment = form.save(commit=False)

            try:
                customer = Customer.objects.get(user=request.user)
            except Customer.DoesNotExist:
                return redirect('home')

            shipment.customer = customer

            if shipment.delivery_type == 'standard':
                shipment.shipping_cost = 100 + (shipment.weight * 50)
            else:
                shipment.shipping_cost = 200 + (shipment.weight * 100)

            shipment.save()

            Notification.objects.create(
                customer=customer,
                shipment=shipment,
                message=f"Your shipment {shipment.tracking_number} has been booked and is pending."
            )

            return render(
                request,
                'booking_success.html',
                {'shipment': shipment}
            )
    else:
        form = ShipmentForm()

    return render(
        request,
        'book_shipment.html',
        {'form': form}
    )


def track_shipment(request):
    shipment = None
    error = None

    if request.method == 'POST':
        tracking_number = request.POST.get(
            'tracking_number',
            ''
        ).strip().upper()

        try:
            shipment = Shipment.objects.get(
                tracking_number=tracking_number
            )
        except Shipment.DoesNotExist:
            error = 'Shipment not found. Please check your tracking number.'

    return render(
        request,
        'track_shipment.html',
        {
            'shipment': shipment,
            'error': error
        }
    )


@staff_member_required
def dashboard(request):
    context = {
        'total_shipments': Shipment.objects.count(),
        'pending_shipments': Shipment.objects.filter(status='pending').count(),
        'in_transit_shipments': Shipment.objects.filter(status='in_transit').count(),
        'delivered_shipments': Shipment.objects.filter(status='delivered').count(),
        'total_customers': Customer.objects.count(),
    }

    return render(request, 'dashboard.html', context)


@login_required
def customer_dashboard(request):
    try:
        customer = Customer.objects.get(user=request.user)
    except Customer.DoesNotExist:
        return redirect('home')

    shipments = Shipment.objects.filter(
        customer=customer
    ).order_by('-date_booked')

    notifications = Notification.objects.filter(
        customer=customer
    ).order_by('-date_created')

    context = {
        'customer': customer,
        'shipments': shipments,
        'notifications': notifications,
        'total_shipments': shipments.count(),
        'pending_shipments': shipments.filter(status='pending').count(),
        'in_transit_shipments': shipments.filter(status='in_transit').count(),
        'delivered_shipments': shipments.filter(status='delivered').count(),
    }

    return render(request, 'customer_dashboard.html', context)


@login_required
def customer_profile(request):
    try:
        customer = Customer.objects.get(user=request.user)
    except Customer.DoesNotExist:
        return redirect('home')

    success = False

    if request.method == 'POST':
        form = CustomerProfileForm(
            request.POST,
            instance=customer
        )

        if form.is_valid():
            form.save()
            success = True
    else:
        form = CustomerProfileForm(instance=customer)

    return render(request, 'customer_profile.html', {
        'customer': customer,
        'form': form,
        'success': success
    })


@staff_member_required
def all_shipments(request):
    shipments = Shipment.objects.all().order_by('-date_booked')

    search_query = request.GET.get('q', '').strip()

    if search_query:
        shipments = shipments.filter(
            Q(tracking_number__icontains=search_query) |
            Q(sender_name__icontains=search_query) |
            Q(receiver_name__icontains=search_query)
        )

    selected_status = request.GET.get('status', '')

    valid_statuses = [
        choice[0] for choice in Shipment.STATUS_CHOICES
    ]

    if selected_status in valid_statuses:
        shipments = shipments.filter(status=selected_status)

    context = {
        'shipments': shipments,
        'search_query': search_query,
        'selected_status': selected_status,
        'status_choices': Shipment.STATUS_CHOICES,
    }

    return render(request, 'all_shipments.html', context)


@staff_member_required
def edit_shipment(request, shipment_id):
    shipment = get_object_or_404(Shipment, id=shipment_id)

    if request.method == 'POST':
        old_status = shipment.status

        form = ShipmentEditForm(request.POST, instance=shipment)

        if form.is_valid():
            shipment = form.save(commit=False)

            if shipment.delivery_type == 'standard':
                shipment.shipping_cost = 100 + (shipment.weight * 50)
            else:
                shipment.shipping_cost = 200 + (shipment.weight * 100)

            shipment.save()

            if old_status != shipment.status and shipment.customer:
                status_messages = {
                    'pending': 'Your shipment is awaiting collection.',
                    'picked_up': 'Your shipment has been collected.',
                    'in_transit': 'Your shipment is on its way.',
                    'delivered': 'Your shipment has been delivered successfully.',
                    'cancelled': 'Your shipment has been cancelled.',
                }

                message = (
                    f"Shipment {shipment.tracking_number}: "
                    f"{status_messages.get(shipment.status, 'Your shipment status has been updated.')}"
                )

                # Create in-app notification
                Notification.objects.create(
                    customer=shipment.customer,
                    shipment=shipment,
                    message=message
                )

                # Send email notification
                send_mail(
                    subject=f"SwiftShip Shipment Update - {shipment.tracking_number}",
                    message=(
                        f"Hello {shipment.customer.full_name},\n\n"
                        f"{message}\n\n"
                        f"Tracking Number: {shipment.tracking_number}\n"
                        f"New Status: {shipment.get_status_display()}\n\n"
                        f"Thank you for choosing SwiftShip."
                    ),
                    from_email=None,
                    recipient_list=[shipment.customer.email],
                    fail_silently=False,
                )
                                # Send SMS notification
                sms_message = (
                    f"Hello {shipment.customer.full_name}, "
                    f"{message} "
                    f"Tracking No: {shipment.tracking_number}. "
                    f"SwiftShip."
                )

                send_sms(
                    shipment.customer.phone,
                    sms_message
                )

            return redirect('all_shipments')
    else:
        form = ShipmentEditForm(instance=shipment)

    return render(request, 'edit_shipment.html', {
        'form': form,
        'shipment': shipment
    })


@login_required
def mark_notification_read(request, notification_id):
    notification = get_object_or_404(
        Notification,
        id=notification_id,
        customer__user=request.user
    )

    if request.method == 'POST':
        notification.is_read = True
        notification.save()

    return redirect('customer_dashboard')
def contact(request):
    if request.method == 'POST':
        from .models import ContactMessage

        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        ContactMessage.objects.create(
            full_name=full_name,
            email=email,
            subject=subject,
            message=message
        )

        return render(request, 'contact.html', {
            'success': 'Your message has been sent successfully!'
        })

    return render(request, 'contact.html')