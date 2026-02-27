from rest_framework.viewsets import ModelViewSet
from .models import Car, Owner
from .serializers import CarSerializer, OwnerSerializer
from .permissions import IsAuthenticatedOrReadOnlySimple

class CarViewSet(ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    permission_classes = [IsAuthenticatedOrReadOnlySimple]


class OwnerViewSet(ModelViewSet):
    queryset = Owner.objects.all()
    serializer_class = OwnerSerializer
    permission_classes = [IsAuthenticatedOrReadOnlySimple]