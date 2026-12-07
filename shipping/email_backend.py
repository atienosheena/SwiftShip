
import requests
from django.conf import settings
from django.core.mail.backends.base import BaseEmailBackend


class BrevoEmailBackend(BaseEmailBackend):

    def send_messages(self, email_messages):
        if not email_messages:
            return 0

        api_key = settings.BREVO_API_KEY
        sender_email = settings.BREVO_SENDER_EMAIL

        if not api_key or not sender_email:
            raise ValueError("Brevo API credentials are missing.")

        headers = {
            "api-key": api_key,
            "Content-Type": "application/json",
            "accept": "application/json",
        }

        sent_count = 0

        for message in email_messages:
            data = {
                "sender": {
                    "name": "SwiftShip",
                    "email": sender_email,
                },
                "to": [
                    {"email": email}
                    for email in message.to
                ],
                "subject": message.subject,
                "textContent": message.body,
            }

            response = requests.post(
                "https://api.brevo.com/v3/smtp/email",
                headers=headers,
                json=data,
                timeout=20,
            )

            response.raise_for_status()
            sent_count += 1

        return sent_count
