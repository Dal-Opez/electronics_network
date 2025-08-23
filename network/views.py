from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Contact, Product, NetworkNode
from .serializers import ContactSerializer, ProductSerializer, NetworkNodeSerializer


class IsActiveUser(permissions.BasePermission):
    """
    Разрешение только для активных пользователей
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_active


class ContactViewSet(viewsets.ModelViewSet):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer
    permission_classes = [permissions.IsAuthenticated, IsActiveUser]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['country', 'city']
    search_fields = ['email', 'country', 'city']


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated, IsActiveUser]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'model']


class NetworkNodeViewSet(viewsets.ModelViewSet):
    queryset = NetworkNode.objects.all()
    serializer_class = NetworkNodeSerializer
    permission_classes = [permissions.IsAuthenticated, IsActiveUser]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['node_type']
    search_fields = ['name', 'contact__email', 'contact__city']

    def get_queryset(self):
        queryset = super().get_queryset()
        country = self.request.query_params.get('country', None)
        if country:
            queryset = queryset.filter(contact__country__iexact=country)
        return queryset.select_related('contact', 'supplier').prefetch_related('products')