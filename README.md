# RoomBooking# 🏢 Meeting Room Booking API (Django + DRF)

This project is a **Meeting Room Booking System API** built using **Django** and **Django REST Framework (DRF)**.

It allows users to:

* Book meeting rooms
* Check room availability
* Cancel bookings
* Track booking history
* Receive email confirmations

---

# 🚀 Features

* ✅ Book a meeting room
* ✅ Prevent double booking (conflict handling)
* ✅ List available rooms with time filtering
* ✅ Cancel bookings
* ✅ Booking history tracking
* ✅ Email notifications (booking & cancellation)
* ✅ Django Admin panel
* ✅ Unit tests included

---

# 📁 Project Structure

```
RoomBooking/
│
├── meeting_booking/
├── rooms/
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│
├── manage.py
├── requirements.txt
```

---

# ⚙️ Setup Instructions

## 1️⃣ Clone Repository

```
git clone <your-repo-url>
cd RoomBooking
```

---

## 2️⃣ Create Virtual Environment

```
python -m venv myenv
```

Activate (Windows):

```
myenv\Scripts\activate
```

---

## 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

If no requirements file:

```
pip install django djangorestframework
```

---

## 4️⃣ Apply Migrations

```
python manage.py makemigrations
python manage.py migrate
```

---

## 5️⃣ Create Superuser

```
python manage.py createsuperuser
```

---

## 6️⃣ Run Server

```
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/
```

Admin Panel:

```
http://127.0.0.1:8000/admin/
```

---

# 🧪 API Endpoints

## 1️⃣ Book Meeting Room

**POST**

```
/api/v1/meeting-rooms/<room_id>/book/
```

### Request Body

```json
{
  "user_email": "user@test.com",
  "start_time": "2026-03-20T10:00:00",
  "end_time": "2026-03-20T12:00:00"
}
```

### Response

* `201 Created` → Booking successful
* `400 Bad Request` → Conflict / invalid data
* `404 Not Found` → Room not found

---

## 2️⃣ Get Available Rooms

**GET**

```
/api/v1/meeting-rooms/available/
```

### Optional Query Params

```
?start_time=2026-03-20T10:00:00&end_time=2026-03-20T12:00:00
```

### Response

```json
[
  {
    "id": 1,
    "name": "Room A",
    "capacity": 10
  }
]
```

---

## 3️⃣ Cancel Booking

**POST**

```
/api/v1/bookings/<booking_id>/cancel/
```

### Response

```json
{
  "message": "Booking cancelled"
}
```

---

# 🛠 Admin Usage

1. Go to:

```
http://127.0.0.1:8000/admin/rooms/meetingroom/
```

2. Add new meeting rooms:

* Name
* Capacity
* Availability

---

# 📧 Email Configuration

Currently uses console backend:

```
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

Emails will be printed in terminal.

For production, configure SMTP in `settings.py`.

---

# 🧪 Running Tests

```
python manage.py test
```

Tests include:

* Booking success
* Booking conflict
* Invalid time
* Room not found
* Available rooms filtering
* Booking cancellation

---

# ⚠️ Assumptions

* No authentication required
* Users can book multiple rooms
* Timezone not enforced
* Conflict handled via overlapping time check

---

# 👨‍💻 Author

Manikandan P

---
