from rest_framework import serializers
from .models import Car, Owner

class OwnerSerializer(serializers.ModelSerializer):
    car_name = serializers.CharField(source="car.name", read_only=True)
    car_brand = serializers.CharField(source="car.brand", read_only=True)

    class Meta:
        model = Owner
        fields = [
            "id",
            "car",
            "car_name",
            "car_brand",
            "full_name",
            "phone",
            "address",
            "passport_number",
            "birth_date",
            "created_at",
        ]

class CarSerializer(serializers.ModelSerializer):
    owners = OwnerSerializer(many=True, read_only=True)

    class Meta:
        model = Car
        fields = [
            "id",
            "name",
            "brand",
            "model",
            "slug",
            "year",
            "color",
            "price",
            "mileage",
            "fuel_type",
            "transmission",
            "body_type",
            "description",
            "created_at",
            "owners",
        ]