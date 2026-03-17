from django.test import TestCase
from rest_framework.test import APIClient
from django.utils import timezone
from datetime import timedelta

from .models import MeetingRoom


class BookingTest(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.room = MeetingRoom.objects.create(
            name="Conference Room",
            capacity=10
        )

    def test_room_booking(self):

        start = timezone.now()
        end = start + timedelta(hours=2)

        response = self.client.post(
            f"/api/v1/meeting-rooms/{self.room.id}/book/",
            {
                "user_email": "test@test.com",
                "start_time": start,
                "end_time": end
            },
            format="json"
        )

        self.assertEqual(response.status_code, 201)

    def test_conflict_booking(self):

        start = timezone.now()
        end = start + timedelta(hours=2)

        self.client.post(
            f"/api/v1/meeting-rooms/{self.room.id}/book/",
            {
                "user_email": "test@test.com",
                "start_time": start,
                "end_time": end
            },
            format="json"
        )

        response = self.client.post(
            f"/api/v1/meeting-rooms/{self.room.id}/book/",
            {
                "user_email": "test2@test.com",
                "start_time": start,
                "end_time": end
            },
            format="json"
        )

        self.assertEqual(response.status_code, 400)