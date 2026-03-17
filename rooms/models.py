from django.db import models


class MeetingRoom(models.Model):
    name = models.CharField(max_length=100)
    capacity = models.IntegerField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Booking(models.Model):
    room = models.ForeignKey(MeetingRoom, on_delete=models.CASCADE, related_name="bookings")
    user_email = models.EmailField()
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_cancelled = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.room.name} ({self.start_time} - {self.end_time})"


class History(models.Model):
    ACTIONS = (
        ("BOOKED", "Booked"),
        ("CANCELLED", "Cancelled"),
    )

    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    action = models.CharField(max_length=20, choices=ACTIONS)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.action} - {self.booking.room.name}"