from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.core.mail import send_mail
from django.utils.dateparse import parse_datetime

from .models import MeetingRoom, Booking, History
from .serializers import BookingSerializer, MeetingRoomSerializer
from django.conf import settings

class BookRoomView(APIView):

    def post(self, request, room_id):

        try:
            room = MeetingRoom.objects.get(id=room_id)
        except MeetingRoom.DoesNotExist:
            return Response({"error": "Room not found"}, status=404)

        data = request.data
        data['room'] = room.id

        serializer = BookingSerializer(data=data)

        if serializer.is_valid():

            booking = serializer.save()

            History.objects.create(
                booking=booking,
                action="BOOKED"
            )

            send_mail(
                "Meeting Room Booking Confirmation",
                f"Room {room.name} booked from {booking.start_time} to {booking.end_time}",
                settings.EMAIL_HOST_USER,
                [booking.user_email],
                fail_silently=False 
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=400)


class AvailableRoomsView(APIView):

    def get(self, request):

        start_time = request.GET.get("start_time")
        end_time = request.GET.get("end_time")

        rooms = MeetingRoom.objects.all()

        if start_time and end_time:

            start_time = parse_datetime(start_time)
            end_time = parse_datetime(end_time)

            booked_rooms = Booking.objects.filter(
                start_time__lt=end_time,
                end_time__gt=start_time,
                is_cancelled=False
            ).values_list("room_id", flat=True)

            rooms = MeetingRoom.objects.exclude(id__in=booked_rooms).only("id", "name")

        serializer = MeetingRoomSerializer(rooms, many=True)

        return Response(serializer.data)


class CancelBookingView(APIView):

    def post(self, request, booking_id):

        try:
            booking = Booking.objects.get(id=booking_id)
        except Booking.DoesNotExist:
            return Response({"error": "Booking not found"}, status=404)

        booking.is_cancelled = True
        booking.save()

        History.objects.create(
            booking=booking,
            action="CANCELLED"
        )

        send_mail(
            "Booking Cancelled",
            f"Your booking for {booking.room.name} has been cancelled.",
            settings.EMAIL_HOST_USER,
            [booking.user_email],
            fail_silently=True
        )

        return Response({"message": "Booking cancelled"})