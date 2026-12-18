from rest_framework import serializers
from .models import Booking

class BookingSerializer(serializers.ModelSerializer):
    property_title = serializers.CharField(source="property.title", read_only=True)
    customer_username = serializers.CharField(source="customer.username", read_only=True)

    class Meta:
        model = Booking
        fields = ["id", "property", "property_title", "customer", "customer_username", "start_date", "end_date", "guests", "status", "created_at"]
        read_only_fields = ["id", "customer", "customer_username", "status", "created_at"]

    def validate(self, attrs):
        start = attrs.get("start_date", getattr(self.instance, "start_date", None))
        end = attrs.get("end_date", getattr(self.instance, "end_date", None))
        prop = attrs.get("property", getattr(self.instance, "property", None))
        guests = attrs.get("guests", getattr(self.instance, "guests", 1))
        if start and end and end <= start:
            raise serializers.ValidationError({"end_date": "La date de fin doit être après la date de début."})
        if prop and guests > prop.capacity:
            raise serializers.ValidationError({"guests": "Le nombre de voyageurs dépasse la capacité du logement."})
        if prop and start and end:
            conflicts = Booking.objects.filter(property=prop, status__in=[Booking.Status.PENDING, Booking.Status.CONFIRMED], start_date__lt=end, end_date__gt=start)
            if self.instance:
                conflicts = conflicts.exclude(pk=self.instance.pk)
            if conflicts.exists():
                raise serializers.ValidationError("Ce logement est déjà réservé sur cette période.")
        return attrs
