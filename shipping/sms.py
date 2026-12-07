
import africastalking
from django.conf import settings


def send_sms(phone_number, message):
    username = settings.AT_USERNAME
    api_key = settings.AT_API_KEY

    africastalking.initialize(username, api_key)

    sms = africastalking.SMS

    # Convert Kenyan numbers to international format
    phone_number = phone_number.strip()

    if phone_number.startswith("0"):
        phone_number = "+254" + phone_number[1:]
    elif phone_number.startswith("254"):
        phone_number = "+" + phone_number

    response = sms.send(message, [phone_number])

    return response
