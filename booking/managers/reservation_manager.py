from django.db import models
from django.core.exceptions import ValidationError

class ReservationManager(models.Manager):
  def create_from_hash(self, params, user):
    from booking.models import Events, Reservations, Tickets
    from django.utils import timezone
  
    #validate event
    event = Events.objects.get(pk=params['event_id'])
    if not event:
      raise ValidationError("Event does not exist")

    ticket_type_ids = [ticket['ticket_type_id'] for ticket in params['tickets']]

    #validate ticket_types
    booking_ticket_types = event.ticket_types.values_list('id', flat=True)
  
    print(set(ticket_type_ids).issubset(booking_ticket_types))
    if not set(ticket_type_ids).issubset(booking_ticket_types):
      raise ValidationError('Ticket types are not consistent with event.')
    
    #create_tickets
    ticket_array = params['tickets']
    tickets = []

    booking = Reservations()
    booking.event_id = event.id
    booking.created_at = timezone.now()
    booking.updated_at = timezone.now()
    booking.user_id = user.id
    booking.status = self.model.ReservationStatus.PENDING
    booking.save()
    total = 0

    for ticket in ticket_array:
      ticket = Tickets.objects.create_from_hash(ticket)
      ticket.reservation_id = booking.id
      total += ticket.ticket_type.price
      ticket.save()

    booking.total = total
    booking.save()
    return booking
  
  def pay(self, params, reservation, ):
    from datetime import datetime
    from django.utils import timezone
    
    valid_card_length = [13, 14, 15, 16, 19]
    card_length = len(params['card'])
  
    if card_length not in valid_card_length:
      raise  ValidationError('Card does not have an accepted lenght')
    
    if not 1 <= int(params['expiration_month']) <= 12:
      raise  ValidationError('Expiration month is incorrect')
    
    present = datetime.now()
    if (int(params['expiration_year']), int(params['expiration_month'])) < (present.year, present.month):
      raise  ValidationError('Card is expired')

    if len(params['cvv']) not in [3, 4]:
      raise  ValidationError('CVV does not have an accepted lenght')
    
    reservation.status = self.model.ReservationStatus.PAID
    reservation.updated_at = timezone.now()
    reservation.save()
    return True




    
