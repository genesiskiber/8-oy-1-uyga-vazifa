from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.authentication import TokenAuthentication

from .models import Car, Owner
from .serializers import CarSerializer, OwnerSerializer
from .permissions import IsAdminOrReadOnly, IsSuperUserOrReadOnly
from .pagination import MyPagination

class CarViewSet(ModelViewSet):
    queryset = Car.objects.prefetch_related("owners").only(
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
    )
    serializer_class = CarSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAdminOrReadOnly]
    pagination_class = MyPagination
    lookup_field = "slug"

    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ["name", "brand", "model", "color", "fuel_type", "body_type", "slug"]
    ordering_fields = ["price", "year", "mileage", "created_at"]
    ordering = ["id"]

class OwnerViewSet(ModelViewSet):
    queryset = Owner.objects.select_related("car").defer("address").all()
    serializer_class = OwnerSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsSuperUserOrReadOnly]
    pagination_class = MyPagination

    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ["full_name", "phone", "passport_number"]
    ordering_fields = ["full_name", "birth_date", "created_at"]
    ordering = ["id"]