from django.test import TestCase
from django.urls import reverse
from users.models import CustomUser
from rest_framework.test import APITestCase, APIClient
from .models import Contact, Product, NetworkNode


class ModelTests(TestCase):
    def setUp(self):
        self.contact = Contact.objects.create(
            email="test@example.com",
            country="Russia",
            city="Moscow",
            street="Lenina",
            house_number="1"
        )

        self.user = CustomUser.objects.create_user(
            username='testuser',
            password='testpass123',
            is_active=True
        )
        self.user.set_password('testpass123')
        self.user.save()

        self.product = Product.objects.create(
            name="Smartphone",
            model="X100",
            release_date="2023-01-01"
        )

    def test_contact_creation(self):
        self.assertEqual(self.contact.email, "test@example.com")
        self.assertEqual(self.contact.country, "Russia")

    def test_product_creation(self):
        self.assertEqual(self.product.name, "Smartphone")
        self.assertEqual(self.product.model, "X100")

    def test_network_node_creation(self):
        network_node = NetworkNode.objects.create(
            name="Test Factory",
            node_type="factory",
            contact=self.contact,
            supplier=None
        )
        network_node.products.add(self.product)

        self.assertEqual(network_node.name, "Test Factory")
        self.assertEqual(network_node.node_type, "factory")
        self.assertEqual(network_node.hierarchy_level, 0)


class APITests(APITestCase):
    def setUp(self):
        self.user = CustomUser.objects.create_user(
            username='testuser',
            password='testpass123',
            is_active=True
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)

        self.contact = Contact.objects.create(
            email="api@example.com",
            country="Russia",
            city="Moscow",
            street="Lenina",
            house_number="1"
        )

        self.product = Product.objects.create(
            name="Test Product",
            model="T100",
            release_date="2023-01-01"
        )

    def test_contacts_list(self):
        url = reverse('network:contact-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_products_list(self):
        url = reverse('network:product-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_network_nodes_list(self):
        network_node = NetworkNode.objects.create(
            name="Test Node",
            node_type="factory",
            contact=self.contact,
            supplier=None
        )
        network_node.products.add(self.product)

        url = reverse('network:networknode-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_filter_by_country(self):
        contact_usa = Contact.objects.create(
            email="usa@example.com",
            country="USA",
            city="New York",
            street="Broadway",
            house_number="100"
        )

        NetworkNode.objects.create(
            name="USA Factory",
            node_type="factory",
            contact=contact_usa,
            supplier=None
        )

        NetworkNode.objects.create(
            name="Russia Factory",
            node_type="factory",
            contact=self.contact,
            supplier=None
        )

        url = reverse('network:networknode-list') + '?country=Russia'
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['name'], "Russia Factory")