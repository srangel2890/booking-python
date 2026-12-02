Overview
This project is a simple booking platform. It allows the user to create events and reservations.

Tech Stack
	•	Python
	•	Django
	•	Django REST Framework
	•	SQLite
	•	JWT
	•	Pytest

Set up
Dependencies are listed in the requirements.txt file. They are installed using pip.
	•	pip install -r requirements.txt
Running the application
Server will run with the following command:
	•	python manage.py runserver <port>


Authentication:
Authentication uses  JWT authentication with a refresh token.
Token can be obtained by calling token/ endpoint (POST) with a valid user and password as payload:

{"username": “<user_email>”, "password": “<password>”}

Response includes a refresh token and the access token that should be sent as Bearer when creating a reservation:
{
    "refresh": "eyJhbGciOiJIUzI1NiIs….”,
    "access": "eyJhbGciOiJIUzI1NiIsInR…”
}

API endpoints
/events/	booking.views.events	events
/events/<int:id>	booking.views.event	event
/reservations/	booking.views.create_reservation	create_reservation
/reservations/<int:id>/pay/	booking.views.pay_reservation	pay_reservation
/tickettypes	booking.views.ticket_types	ticket_types
/tickettypes/<int:id>	booking.views.ticket_type	ticket_type
/token/	rest_framework_simplejwt.views.TokenObtainPairView token_obtain_pair
/token/refresh/	rest_framework_simplejwt.views.TokenRefreshView token_refresh
/users/	booking.views.users	users
/users/<int:id>	booking.views.user	user

For more information on payloads refer to payloads.txt file


Running tests
Tests are located on booking/tests
Run them by using pytest command
	•	pytest tests/events.py 

Database
This project uses an existing SQL Lite database with unmanaged Django Models.
To configure the databases create an .env file and set the  DATABASE_URL  variable.

Payment processing
Payments are not  processed in this version because External API credentials must not be provided for this project . The method pay is a mock that performs validations on payment data, but will accept any mock data that meets the accepted validation requirement.
