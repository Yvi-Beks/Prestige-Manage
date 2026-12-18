from rest_framework import permissions, viewsets
from rest_framework.exceptions import PermissionDenied
from .models import Booking
from .serializers import BookingSerializer

class BookingViewSet(viewsets.ModelViewSet):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Booking.objects.select_related("property", "customer")
        if self.request.user.is_staff:
            return queryset.all()
        return queryset.filter(customer=self.request.user)

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)

    def perform_update(self, serializer):
        booking = self.get_object()
        if booking.customer_id != self.request.user.id and not self.request.user.is_staff:
            raise PermissionDenied("Vous ne pouvez modifier que vos réservations.")
        serializer.save()

    def perform_destroy(self, instance):
        if instance.customer_id != self.request.user.id and not self.request.user.is_staff:
            raise PermissionDenied("Vous ne pouvez supprimer que vos réservations.")
        instance.delete()
