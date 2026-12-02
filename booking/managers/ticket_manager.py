from django.db import models
import random, string

class TicketManager(models.Manager):
  def generate_code(self):
    return ''.join(random.choice(string.ascii_lowercase + string.digits) for _ in range(10))
  
  def create_from_hash(self, params):
      from booking.models import Tickets
      from django.utils import timezone

      ticket = Tickets()
      ticket.ticket_type_id = params["ticket_type_id"]
      ticket.attendee_name = params["attendee_name"]
      ticket.attendee_email = params["attendee_email"]
      ticket.created_at = timezone.now()
      ticket.updated_at = timezone.now()
      ticket.code = self.generate_code()
      return ticket
    
