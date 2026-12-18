from django.contrib import admin
from .models import Property

@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ("title", "city", "nightly_price", "capacity", "status", "owner")
    list_filter = ("status", "city")
    search_fields = ("title", "address", "city")
