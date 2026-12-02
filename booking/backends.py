from django.contrib.auth.hashers import check_password
from booking.models import Users

class UserBackend(object): 
  def authenticate(self, request, username=None, password=None):
    try:
      user = Users.objects.get(email=username)
      if check_password(password, user.password_digest):
        return user
    except Users.DoesNotExist:
      return None
 
  def get_user(self, user_id):
    try:
	    return Users.objects.get(pk=user_id)
    except Users.DoesNotExist:
      return None