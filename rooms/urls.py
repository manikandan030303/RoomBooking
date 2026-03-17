from django.urls import path
from .views import BookRoomView, AvailableRoomsView, CancelBookingView

urlpatterns = [

    path(
        "api/v1/meeting-rooms/<int:room_id>/book/",
        BookRoomView.as_view()
    ),

    path(
        "api/v1/meeting-rooms/available/",
        AvailableRoomsView.as_view()
    ),

    path(
        "api/v1/bookings/<int:booking_id>/cancel/",
        CancelBookingView.as_view()
    ),

]