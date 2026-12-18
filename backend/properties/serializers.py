from rest_framework import serializers
from .models import Property

class PropertySerializer(serializers.ModelSerializer):
    owner_username = serializers.CharField(source="owner.username", read_only=True)

    class Meta:
        model = Property
        fields = ["id", "owner", "owner_username", "title", "description", "address", "city",
                  "nightly_price", "capacity", "status", "created_at"]
        read_only_fields = ["id", "owner", "owner_username", "created_at"]

    def validate_nightly_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Le prix doit être supérieur à zéro.")
        return value

    def validate_capacity(self, value):
        if value < 1:
            raise serializers.ValidationError("La capacité doit être au moins égale à 1.")
        return value
