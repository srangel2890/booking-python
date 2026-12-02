import pytest
from rest_framework.test import APIClient
from booking.models import Events, Users
from django.utils import timezone
import json

@pytest.mark.django_db
def test_get_events():
  
  user = Users.objects.create(
    name = "org user",
    email = "org@booking.com",
    role = 2,
    created_at = timezone.now(),
    updated_at = timezone.now()
  )

  Events.objects.create(
        name = "event_name",
        description = "2027-01-01 14:30",
        starts_at = "2027-01-02 14:30",
        ends_at = "2027-01-02 14:30",
        capacity = 2000,
        user_id =  user,
        venue_id = 1,
        created_at = timezone.now(),
        updated_at = timezone.now()
      )
  client = APIClient()
  response = client.get("/events/")
  data = json.loads(response.content.decode("utf-8"))
  assert response.status_code == 200
  assert len(data) == 1
  assert data[0]["fields"]["name"] == "event_name"




