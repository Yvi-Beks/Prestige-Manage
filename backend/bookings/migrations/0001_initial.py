import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ("properties", "0001_initial"),
    ]
    operations = [
        migrations.CreateModel(
            name="Booking",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("start_date", models.DateField()),
                ("end_date", models.DateField()),
                ("guests", models.PositiveIntegerField(default=1)),
                ("status", models.CharField(choices=[("pending", "En attente"), ("confirmed", "Confirmée"), ("cancelled", "Annulée")], default="pending", max_length=20)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("customer", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="bookings", to=settings.AUTH_USER_MODEL)),
                ("property", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="bookings", to="properties.property")),
            ],
            options={"ordering": ["-created_at"], "constraints": [
                models.CheckConstraint(condition=models.Q(("end_date__gt", models.F("start_date"))), name="booking_end_after_start"),
                models.CheckConstraint(condition=models.Q(("guests__gte", 1)), name="booking_guests_positive"),
            ]},
        ),
    ]
