from django.db import models
import random, string

class UserManager(models.Manager):
  def create_from_hash(self, params):
    from booking.models import Users
    from django.contrib.auth.hashers import make_password
    from django.utils import timezone

    user = Users()
    user.name = params["name"]
    user.email = params["email"]
    user.password_digest = make_password(params["password"])
    user.role = params["role"]
    user.created_at = timezone.now()
    user.updated_at = timezone.now()
    user.save()
    return user

  def update_from_hash(self, params, user):
      from booking.models import Users
      from django.contrib.auth.hashers import make_password
      from django.utils import timezone
  
      user.name = params["name"]
      user.role = params["role"]
      user.updated_at = timezone.now()
      
      if 'password' in params.keys():
        user.password_digest = make_password(params["password"])
      
      user.save()
      return user
    
