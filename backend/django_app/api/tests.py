from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from .models import Store
from datetime import time

# Create your tests here.
class StoreCRUDTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.store_data = {
            "name": "Test Store",
            "zip": 12345,
            "address": "1234 First St.",
            "latitude": 11.46966,
            "longitude": -146.63588,
            "hour_open": "06:00:00",
            "hour_close": "10:00:00"
        }
        self.store = Store.objects.create(**self.store_data)
        self.store_url = reverse('store-list')
        return super().setUp()
    
    def test_create_store(self):
        new_store_data = {
            "name": "New Store",
            "zip": 11111,
            "address": "123 Second St.",
            "latitude": 21.33050,
            "longitude": 135.06505,
            "hour_open": "05:00:00",
            "hour_close": "11:00:00"
        }

        response = self.client.post(self.store_url, new_store_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Store.objects.count(), 2)

    def test_read_store_list(self):
        response = self.client.get(self.store_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("Test Store", str(response.data))

    def test_update_store(self):
        update_url = reverse('store-detail', kwargs={'pk': self.store.pk})
        updated_data = self.store_data.copy()
        updated_data["name"] = "Updated Store"
        response = self.client.put(update_url, updated_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.store.refresh_from_db()
        self.assertEqual(self.store.name, "Updated Store")

    def test_delete_store(self):
        delete_url = reverse('store-detail', kwargs={'pk': self.store.pk})
        response = self.client.delete(delete_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Store.objects.count(), 0)