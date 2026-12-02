from rest_framework import serializers
from .models import Events, TicketTypes, Tickets, Reservations

class TicketTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = TicketTypes
        fields = '__all__'

class EventSerializer(serializers.ModelSerializer):
    TicketType = TicketTypeSerializer(many=True, read_only=True)

    class Meta:
        model = Events
        fields = '__all__'

class TicketSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tickets
        fields = '__all__'

class ReservationSerializer(serializers.ModelSerializer):
    tickets = TicketSerializer(many=True, read_only=True)

    class Meta:
        model = Reservations
        fields = '__all__'

        