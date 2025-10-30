from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient, APITestCase
from .models import Store, GroceryItem
from datetime import time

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


class GroceryItemCRUDTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.store = Store.objects.create(name="CRUD Store")
        self.item_data = {"name": "Test Item", "brand": "BrandA", "price": 2.99, "availability": 5, "store_id": self.store}
        self.item = GroceryItem.objects.create(**self.item_data)
        self.item_url = reverse('groceryitem-list')

    def test_create_item(self):
        new_store = Store.objects.create(name="New Store")
        new_item_data = {"name": "New Item", "brand": "BrandB", "price": 1.99, "availability": 3, "store_id": new_store.id}
        response = self.client.post(self.item_url, new_item_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(GroceryItem.objects.count(), 2)

    def test_read_item_list(self):
        response = self.client.get(self.item_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("Test Item", str(response.data))

    def test_update_item(self):
        update_url = reverse('groceryitem-detail', kwargs={'pk': self.item.pk})
        updated_data = self.item_data.copy()
        updated_data["name"] = "Updated Item"
        response = self.client.put(update_url, updated_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.item.refresh_from_db()
        self.assertEqual(self.item.name, "Updated Item")

    def test_delete_item(self):
        delete_url = reverse('groceryitem-detail', kwargs={'pk': self.item.pk})
        response = self.client.delete(delete_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(GroceryItem.objects.count(), 0)

class StoreSelectionTests(APITestCase):
    def setUp(self):
        self.store_a = Store.objects.create(name="Harris Teeter", location="Charlotte")
        self.store_b = Store.objects.create(name="Target", location="Charlotte")
        self.store_empty = Store.objects.create(name="Aldi", location="Charlotte")  # no items

        GroceryItem.objects.create(
            store_id=self.store_a, name="Milk", brand="Horizon", price=3.50, availability=10
        )
        GroceryItem.objects.create(
            store_id=self.store_b, name="Milk", brand="Great Value", price=3.50, availability=20
        )

    def test_switch_store_shows_correct_data(self):
        url = f"/api/grocery-items/by-store/{self.store_b.id}/"
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("Now viewing prices from", response.data["message"])
        self.assertEqual(response.data["store_selected"], self.store_b.name)
        self.assertGreater(len(response.data["data"]), 0)

    def test_show_confirmation_on_store_change(self):
        url = f"/api/grocery-items/by-store/{self.store_a.id}/"
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["store_selected"], "Harris Teeter")
        self.assertIn("Now viewing prices from", response.data["message"])

    def test_store_with_no_data(self):
        url = f"/api/grocery-items/by-store/{self.store_empty.id}/"
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("Price data for", response.data["message"])
        self.assertIn("Previous store data remains visible", str(response.data))

    def test_invalid_store(self):
        url = "/api/grocery-items/by-store/999/"
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertIn("does not exist", response.data["message"])

    def test_default_store_view(self):
        url = "/api/grocery-items/"
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

