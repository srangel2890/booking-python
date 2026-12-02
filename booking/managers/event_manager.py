from django.db import models
import random, string

class EventManager(models.Manager):
  def create_from_hash(self, params, user):
      from booking.models import Events
      from django.utils import timezone

      event = Events()
      event.name = params['name']
      event.description = params['description']
      event.starts_at = params['starts_at']
      event.ends_at = params['ends_at']
      event.sales_end_date = params['sales_end_at']
      event.capacity = params['capacity']
      event.user_id = user
      event.venue_id = params['venue_id']
      event.created_at = timezone.now()
      event.updated_at = timezone.now()
      event.save()
      return event

  def update_from_hash(self, params, event):
      from django.utils import timezone
      
      event.name = params['name']
      event.description = params['description']
      event.starts_at = params['starts_at']
      event.ends_at = params['ends_at']
      event.sales_end_date = params['sales_end_at']
      event.capacity = params['capacity']
      event.venue_id = params['venue_id']
      event.updated_at = timezone.now()
      event.save() 
     
