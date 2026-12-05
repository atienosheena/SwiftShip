
from django import forms
from django.contrib.auth.models import User

from .models import Customer, Shipment


class CustomerForm(forms.ModelForm):

    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'placeholder': 'Choose a username'
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Create a password'
        })
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Confirm your password'
        })
    )

    class Meta:
        model = Customer
        fields = [
            'full_name',
            'email',
            'phone',
            'address'
        ]

        widgets = {
            'full_name': forms.TextInput(attrs={
                'placeholder': 'Enter your full name'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter your email'
            }),
            'phone': forms.TextInput(attrs={
                'placeholder': 'Enter your phone number'
            }),
            'address': forms.Textarea(attrs={
                'placeholder': 'Enter your address',
                'rows': 4
            }),
        }

    def clean_username(self):
        username = self.cleaned_data['username'].strip()

        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError(
                'This username is already taken. Please choose another.'
            )

        return username

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password:
            if password != confirm_password:
                raise forms.ValidationError(
                    'Passwords do not match.'
                )

        return cleaned_data

    def save(self, commit=True):
        customer = super().save(commit=False)

        username = self.cleaned_data['username']
        password = self.cleaned_data['password']

        if commit:
            user = User.objects.create_user(
                username=username,
                email=customer.email,
                password=password
            )

            customer.user = user
            customer.save()

        return customer


class ShipmentForm(forms.ModelForm):

    class Meta:
        model = Shipment
        fields = [
            'sender_name',
            'sender_phone',
            'pickup_address',
            'receiver_name',
            'receiver_phone',
            'delivery_address',
            'package_description',
            'weight',
            'delivery_type'
        ]


class ShipmentEditForm(forms.ModelForm):

    class Meta:
        model = Shipment
        fields = [
            'sender_name',
            'sender_phone',
            'pickup_address',
            'receiver_name',
            'receiver_phone',
            'delivery_address',
            'package_description',
            'weight',
            'delivery_type',
            'status'
        ]
class CustomerProfileForm(forms.ModelForm):

    class Meta:
        model = Customer

        fields = [
            'full_name',
            'email',
            'phone',
            'address'
        ]