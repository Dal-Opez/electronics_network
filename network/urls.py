from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .apps import NetworkConfig

app_name = NetworkConfig.name

router = DefaultRouter()
router.register(r"contacts", views.ContactViewSet, basename="contact")
router.register(r"products", views.ProductViewSet, basename="product")
router.register(r"nodes", views.NetworkNodeViewSet, basename="networknode")

urlpatterns = [
    path("", include(router.urls)),
]