from django.urls import path
from .views import (
    CarListCreateView, CarRetrieveUpdateDestroyView,
    OwnerListCreateView, OwnerRetrieveUpdateDestroyView,
)

urlpatterns = [
    path("cars/", CarListCreateView.as_view(), name="car_list_create"),
    path("cars/<int:pk>/", CarRetrieveUpdateDestroyView.as_view(), name="car_detail"),
    path("owners/", OwnerListCreateView.as_view(), name="owner_list_create"),
    path("owners/<int:pk>/", OwnerRetrieveUpdateDestroyView.as_view(), name="owner_detail"),
]