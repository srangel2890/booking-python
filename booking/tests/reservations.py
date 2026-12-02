import pytest
import json
from rest_framework.test import APIClient
from booking.models import Reservations, Events, Users, TicketTypes
from django.utils import timezone
from rest_framework_simplejwt.tokens import RefreshToken


@pytest.mark.django_db
def test_create_reservations():

  organizer = Users.objects.create(
    name = "org user",
    email = "org@booking.com",
    role = 2,
    created_at = timezone.now(),
    updated_at = timezone.now()
  )

  attendee = Users.objects.create(
    name = "attendee user",
    email = "attendee@booking.com",
    role = 0,
    created_at = timezone.now(),
    updated_at = timezone.now()
  )

  event = Events.objects.create(
        name = "event_name",
        description = "2027-01-01 14:30",
        starts_at = "2027-01-02 14:30",
        ends_at = "2027-01-02 14:30",
        capacity = 2000,
        user_id =  organizer,
        venue_id = 1,
        created_at = timezone.now(),
        updated_at = timezone.now()
      )

  ticket_type = TicketTypes.objects.create(
      name = "Event Ticket Types",
      price = 100.00,
      event =  event,
      quantity = 50,
      created_at = timezone.now(),
      updated_at = timezone.now()
    )
  
  body = {
    "reservation": {
        "event_id": event.id,
        "tickets": [
            {
                "ticket_type_id": ticket_type.id,
                "attendee_name": "Sara",
                "attendee_email": "sara@example.com"
            },
            {
                "ticket_type_id": ticket_type.id,
                "attendee_name": "Sara",
                "attendee_email": "sara@example.com"
            }
        ]
    }
  }
  token = RefreshToken.for_user(attendee).access_token
  client = APIClient()
  client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
  response = client.post("/reservations/", body, format="json")
  assert response.status_code == 200

  