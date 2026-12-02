import pytest
from django.db import connection
from booking.models import (
    Users,
    Venues,
    Events,
    TicketTypes,
    Reservations,
    Tickets
)


@pytest.fixture(scope="session", autouse=True)
def create_tables(django_db_setup, django_db_blocker):
    with django_db_blocker.unblock():
        with connection.schema_editor() as schema_editor:
            schema_editor.create_model(Users)
            schema_editor.create_model(Venues)
            schema_editor.create_model(Events)
            schema_editor.create_model(TicketTypes)
            schema_editor.create_model(Reservations)
            schema_editor.create_model(Tickets)