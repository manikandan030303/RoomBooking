from rest_framework import serializers
from .models import MeetingRoom, Booking


class MeetingRoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeetingRoom
        fields = ['id', 'name', 'capacity']


class BookingSerializer(serializers.ModelSerializer):

    class Meta:
        model = Booking
        fields = ['id', 'room', 'user_email', 'start_time', 'end_time']

    def validate(self, data):
        start = data['start_time']
        end = data['end_time']

        if start >= end:
            raise serializers.ValidationError("End time must be greater than start time")

        room = data['room']

        conflict = Booking.objects.filter(
            room=room,
            is_cancelled=False,
            start_time__lt=end,
            end_time__gt=start
        ).exists()

        if conflict:
            raise serializers.ValidationError("Room already booked for this time")

        return data