from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CarViewSet, OwnerViewSet

router = DefaultRouter()
router.register("cars", CarViewSet, basename="cars")
router.register("owners", OwnerViewSet, basename="owners")

urlpatterns = [
    path("", include(router.urls)),
]