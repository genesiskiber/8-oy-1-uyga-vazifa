from rest_framework import generics
from .models import Car, Owner
from .serializers import CarSerializer, OwnerSerializer
from .permissions import IsAuthenticatedOrReadOnly, IsStaffOrReadOnly

class CarListCreateView(generics.ListCreateAPIView):
    queryset = Car.objects.all().order_by("-id")
    serializer_class = CarSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]  

class CarRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    permission_classes = [IsStaffOrReadOnly]           

class OwnerListCreateView(generics.ListCreateAPIView):
    queryset = Owner.objects.select_related("car").all().order_by("-id")
    serializer_class = OwnerSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class OwnerRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Owner.objects.select_related("car").all()
    serializer_class = OwnerSerializer
    permission_classes = [IsStaffOrReadOnly]