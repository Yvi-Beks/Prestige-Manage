from datetime import date, timedelta
from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient
from .models import Property
from bookings.models import Booking

User = get_user_model()

class BookingAvailabilityTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(username="owner", password="StrongPass123!")
        self.customer = User.objects.create_user(username="customer", password="StrongPass123!")
        self.property = Property.objects.create(owner=self.owner, title="Appartement centre", address="1 rue de Paris", city="Lyon", nightly_price="95.00", capacity=3)
        self.client = APIClient()
        self.client.force_authenticate(self.customer)

    def test_overlapping_booking_is_rejected(self):
        start = date.today() + timedelta(days=10)
        end = start + timedelta(days=3)
        Booking.objects.create(property=self.property, customer=self.customer, start_date=start, end_date=end, guests=2)
        response = self.client.post("/api/bookings/", {"property": self.property.id, "start_date": start.isoformat(), "end_date": (end + timedelta(days=1)).isoformat(), "guests": 2}, format="json")
        self.assertEqual(response.status_code, 400)

    def test_end_date_must_follow_start_date(self):
        start = date.today() + timedelta(days=10)
        response = self.client.post("/api/bookings/", {"property": self.property.id, "start_date": start.isoformat(), "end_date": start.isoformat(), "guests": 1}, format="json")
        self.assertEqual(response.status_code, 400)
