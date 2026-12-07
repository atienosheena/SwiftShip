# 📦 SwiftShip – Online Shipping Management System

## About the Project

SwiftShip is a web-based shipping management system developed using Python and Django. It is designed to simplify shipment booking, parcel tracking, delivery management and communication between customers and administrators.

The system provides customers with a convenient way to book shipments and track their parcels while allowing administrators to manage shipments, customers and customer enquiries.

## Features

### Customer Features
- Customer registration and login.
- Personal customer dashboard.
- Customer profile management.
- Online shipment booking.
- Automatic delivery cost calculation.
- Parcel tracking using tracking numbers.
- Shipment history.
- In-app notifications.
- Email notifications.
- Contact Us form.

### Administrator Features
- Secure Django administration panel.
- Customer management.
- Shipment management.
- Shipment status updates.
- Search and filter shipments.
- Customer notification management.
- Contact message management.
- Custom administrative dashboard with statistics.
- Enhanced admin interface using Django Jazzmin.

### Notification Services
- Email notifications through Brevo API.
- SMS integration through Africa's Talking Sandbox.
- In-app shipment notifications.

**Note:** Africa's Talking is currently configured in Sandbox mode for testing. Real SMS delivery requires production approval.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| HTML5 | Web page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Interactive functionality |
| SQLite | Development database |
| MySQL | Planned database option |
| Django Jazzmin | Admin interface customization |
| Brevo API | Email notifications |
| Africa's Talking | SMS integration |
| Git and GitHub | Version control and source code hosting |

## Project Structure

```text
online shipping/
│
├── manage.py
├── db.sqlite3
├── .env
├── .gitignore
│
├── shipping/
│   ├── migrations/
│   ├── templates/
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   ├── email_backend.py
│   └── sms.py
│
└── shipping_system/
    ├── settings.py
    ├── urls.py
    └── wsgi.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/atienosheena/SwiftShip.git
```

### 2. Navigate into the project folder

```bash
cd SwiftShip
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install the required packages

```bash
pip install django requests africastalking python-dotenv django-jazzmin
```

### 6. Configure environment variables

Create a `.env` file in the project root, alongside `manage.py`.

Add your own credentials:

```env
SECRET_KEY=your_django_secret_key
BREVO_API_KEY=your_brevo_api_key
BREVO_SENDER_EMAIL=your_verified_sender_email
AT_USERNAME=sandbox
AT_API_KEY=your_africas_talking_api_key
```

Never upload your actual `.env` file or API keys to GitHub.

### 7. Apply database migrations

```bash
python manage.py migrate
```

### 8. Create an administrator account

```bash
python manage.py createsuperuser
```

### 9. Start the development server

```bash
python manage.py runserver
```

Open the application in your browser:

- Homepage: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/

## Future Improvements

- Deployment to a public hosting platform.
- Production SMS notifications.
- Online payment integration.
- Advanced shipment analytics.
- Improved customer support functionality.

## Project Repository

GitHub: https://github.com/atienosheena/SwiftShip

## Developer

Developed as a personal Information and Communication Technology (ICT) project.

**SwiftShip – Smart Shipping. Simple Tracking. Reliable Service.**