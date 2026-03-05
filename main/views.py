from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Car, Owner
from .serializers import CarSerializer, OwnerSerializer


class CarViewSet(ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer

    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['name', 'brand', 'color']      
    ordering_fields = ['year', 'price', 'mileage'] 
    ordering = ['-id']                              


class OwnerViewSet(ModelViewSet):
    queryset = Owner.objects.all()
    serializer_class = OwnerSerializer

    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['full_name', 'phone', 'passport', 'address', 'car__name', 'car__brand']
    ordering_fields = ['created_at', 'full_name']
    ordering = ['-created_at']