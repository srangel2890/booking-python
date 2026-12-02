# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models
from .managers.reservation_manager import ReservationManager
from .managers.ticket_manager import TicketManager
from .managers.event_manager import EventManager
from .managers.user_manager import UserManager


class Users(models.Model):
    class UserRole(models.IntegerChoices):
            ATTENDEE = 0, "attendee"
            STAFF = 1, "staff"
            ORGANIZER = 2, "organizer"
            ADMIN = 3, "admin"

    name = models.CharField()
    email = models.CharField()
    password_digest = models.CharField()
    role = models.IntegerField(
        choices=UserRole.choices,
        default=UserRole.ATTENDEE
    )
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    is_active = True
    is_authenticated = True
     
    objects = UserManager()
    class Meta:
        managed = False
        db_table = 'users'


class Venues(models.Model):
    name = models.CharField(blank=True, null=True)
    address = models.CharField(blank=True, null=True)
    capacity = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'venues'


class Events(models.Model):
    name = models.CharField()
    description = models.CharField(blank=True, null=True)
    starts_at = models.DateTimeField(blank=True, null=True)
    ends_at = models.DateTimeField(blank=True, null=True)
    sales_end_date = models.DateTimeField(blank=True, null=True)
    capacity = models.IntegerField(blank=True, null=True)
    status = models.IntegerField(blank=True, null=True)
    user_id = models.ForeignKey("Users", related_name='events', db_column='user_id',  on_delete=models.CASCADE)
    venue_id = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    objects = EventManager()
    class Meta:
        managed = False
        db_table = 'events'


class TicketTypes(models.Model):
    name = models.CharField(blank=True, null=True)
    price = models.DecimalField(blank=True, null=True, max_digits=10, decimal_places=2)
    event =  models.ForeignKey("Events", related_name='ticket_types', db_column='event_id',  on_delete=models.CASCADE)
    quantity = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'ticket_types'


class Reservations(models.Model):
    class ReservationStatus(models.IntegerChoices):
            PENDING = 1, "pending"
            PAID = 2, "paid"
            EXPIRED = 3, "expired"

    status = models.IntegerField(
        choices=ReservationStatus.choices,
        default=ReservationStatus.PENDING
    )
    total = models.DecimalField(blank=True, null=True, max_digits=10, decimal_places=2)
    confirmation_code = models.CharField(blank=True, null=True)
    user = models.ForeignKey("Users", related_name='reservations', db_column='user_id',  on_delete=models.CASCADE)
    event = models.ForeignKey("Events", related_name='reservations', db_column='event_id',  on_delete=models.CASCADE)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    objects = ReservationManager()
    class Meta:
        managed = False
        db_table = 'reservations'
    


class Tickets(models.Model):
    code = models.CharField(unique=True)
    reservation = models.ForeignKey("Reservations", related_name='tickets', db_column='reservation_id',  on_delete=models.CASCADE)
    ticket_type = models.ForeignKey("TicketTypes", related_name='tickets', db_column='ticket_type_id',  on_delete=models.PROTECT)
    attendee_name = models.CharField(blank=True, null=True)
    attendee_email = models.CharField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    
    objects = TicketManager()

    class Meta:
        managed = False
        db_table = 'tickets'
