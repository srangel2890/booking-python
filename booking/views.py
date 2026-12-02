from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, Http404,JsonResponse
from django.core import serializers
from django.core.exceptions import BadRequest, ValidationError
from rest_framework.decorators import api_view
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.decorators import permission_classes
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly

from booking.models import Events, Reservations, Users, TicketTypes
from booking.serializers import EventSerializer, ReservationSerializer


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticatedOrReadOnly])
def events(request):
  if request.method == 'GET':
    data = serializers.serialize("json", Events.objects.all())
    return HttpResponse(data)
  elif request.method == 'POST':
    try:
        event = Events.objects.create_from_hash(request.data["event"], request.user)
        event_serializer = EventSerializer(event)
        return JsonResponse(event_serializer.data)
    except ValidationError as e:
         raise BadRequest('Invalid request: ' + e.message)

@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def event(request, id):
  try: 
    event = Events.objects.get(pk=id)
    if request.method == 'PUT':
      Events.objects.update_from_hash(request.data["event"], event)
      event.refresh_from_db()
    elif request.method == 'DELETE':
      event.delete()

    event_serializer = EventSerializer(event)
    return HttpResponse(JsonResponse(event_serializer.data))
  except Events.DoesNotExist:
    raise Http404("Event does not exist")

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_reservation(request):
  try:
    reservation = Reservations.objects.create_from_hash(request.data["reservation"], request.user)
    reservation_serializer = ReservationSerializer(reservation)
    return JsonResponse(reservation_serializer.data)
  except ValidationError as e:
    raise BadRequest('Invalid request: ' + e.message)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def pay_reservation(request, id):
  try:
    reservation = Reservations.objects.get(pk=id)
    Reservations.objects.pay(request.data["payment_info"], reservation)
    reservation.refresh_from_db()
    reservation_serializer = ReservationSerializer(reservation)
    return JsonResponse(reservation_serializer.data)
  except Reservations.DoesNotExist:
      raise Http404("Event does not exist")
  except ValidationError as e:
      raise BadRequest('Payment Failed: ' + e.message)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def users(request):
    try:
      user = Users.objects.create_from_hash(request.data["user"])
      data = serializers.serialize("json", [user])
      return HttpResponse(data)
    except ValidationError as e:
      raise BadRequest('Invalid request: ' + e.message)
    
@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def user(request, id):
    try:
      user = Users.objects.get(pk=id)
      if request.method == 'PUT':
        Users.objects.update_from_hash(request.data["user"], user)
        user.refresh_from_db()
      elif request.method == 'DELETE':
        user.delete()
      data = serializers.serialize("json", [user])
      return HttpResponse(data)
    except ValidationError as e:
      raise BadRequest('Invalid request: ' + e.message)