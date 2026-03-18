from django.test import TestCase
from rest_framework.test import APIClient
from django.utils import timezone
from datetime import timedelta

from .models import MeetingRoom, Booking


class MeetingRoomAPITest(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.room1 = MeetingRoom.objects.create(
            name="Room A",
            capacity=10
        )
        self.room2 = MeetingRoom.objects.create(
            name="Room B",
            capacity=5
        )

        self.start_time = timezone.now()
        self.end_time = self.start_time + timedelta(hours=2)

    # 1. Test successful booking
    def test_successful_booking(self):
        response = self.client.post(
            f"/api/v1/meeting-rooms/{self.room1.id}/book/",
            {
                "user_email": "test@test.com",
                "start_time": self.start_time,
                "end_time": self.end_time
            },
            format="json"
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Booking.objects.count(), 1)

    # 2. Test booking conflict
    def test_booking_conflict(self):

        Booking.objects.create(
            room=self.room1,
            user_email="test@test.com",
            start_time=self.start_time,
            end_time=self.end_time
        )

        response = self.client.post(
            f"/api/v1/meeting-rooms/{self.room1.id}/book/",
            {
                "user_email": "test2@test.com",
                "start_time": self.start_time,
                "end_time": self.end_time
            },
            format="json"
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("non_field_errors", response.data)

    # 3. Invalid time range
    def test_invalid_time_range(self):
        response = self.client.post(
            f"/api/v1/meeting-rooms/{self.room1.id}/book/",
            {
                "user_email": "test@test.com",
                "start_time": self.end_time,
                "end_time": self.start_time
            },
            format="json"
        )

        self.assertEqual(response.status_code, 400)

    # 4. Room not found
    def test_room_not_found(self):
        response = self.client.post(
            "/api/v1/meeting-rooms/999/book/",
            {
                "user_email": "test@test.com",
                "start_time": self.start_time,
                "end_time": self.end_time
            },
            format="json"
        )

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.data["error"], "Room not found")

    # 5. Get available rooms (no filter)
    def test_get_all_available_rooms(self):
        response = self.client.get("/api/v1/meeting-rooms/available/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 2)
        
    # 6. Cancel booking
    def test_cancel_booking(self):

        booking = Booking.objects.create(
            room=self.room1,
            user_email="test@test.com",
            start_time=self.start_time,
            end_time=self.end_time
        )

        response = self.client.post(
            f"/api/v1/bookings/{booking.id}/cancel/"
        )

        booking.refresh_from_db()

        self.assertEqual(response.status_code, 200)
        self.assertTrue(booking.is_cancelled)

    # 7. Cancel non-existing booking
    def test_cancel_booking_not_found(self):
        response = self.client.post(
            "/api/v1/bookings/999/cancel/"
        )

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.data["error"], "Booking not found")