from django.test import TestCase
from django.urls import reverse
from product_app.models import Products

#python manage.py test product_app.tests.test_integration

class ProductIntegrationTestCase(TestCase):
    def setUp(self):
        # Create a sample product for testing
        self.product = Products.objects.create(
            name="Test Product",
            description="This is a test product.",
            price=9.99,
            stock=100
        )

    def test_product_list_view(self):
        # Test the product list view
        response = self.client.get(reverse('product_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.product.name)

    def test_product_detail_view(self):
        # Test the product detail view
        response = self.client.get(reverse('product_detail', args=[self.product.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.product.description)