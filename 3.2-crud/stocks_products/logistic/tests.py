from rest_framework import status
from rest_framework.test import APITestCase

from .models import Product, Stock, StockProduct


class ProductTestCase(APITestCase):

    def test_create_product(self):
        data = {
            'title': 'Ноутбук',
            'description': 'Игровой ноутбук',
        }

        response = self.client.post(
            '/api/v1/products/',
            data,
            format='json',
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Product.objects.count(), 1)
        self.assertEqual(Product.objects.get().title, 'Ноутбук')

    def test_get_products(self):
        Product.objects.create(title='Ноутбук')

        response = self.client.get('/api/v1/products/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 1)

    def test_duplicate_product(self):
        Product.objects.create(title='Ноутбук')

        response = self.client.post(
            '/api/v1/products/',
            {'title': 'Ноутбук'},
            format='json',
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)