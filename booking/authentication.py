from booking.models import Users
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.exceptions import AuthenticationFailed

class Authentication(JWTAuthentication): 

  def get_user(self, validated_token):
    try:
      user = Users.objects.get(pk=validated_token['user_id'])
      return user
    except Users.DoesNotExist:
      raise AuthenticationFailed('User not found')