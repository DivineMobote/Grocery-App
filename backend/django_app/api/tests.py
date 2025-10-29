from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Store, GroceryItem


# Create your tests here.
class StoreSelectionTests(APITestCase):
    def setUp(self):
        self.store_a = Store.objects.create(name = "Harris Teeter", location = "Charlotte")
        self.store_b = Store.objects.create(name = "Target", location = "Charlotte")
        self.store_empty = Store.objets.crewate(name = "Target", location = "Charlotte")

        GroceryItem.objects.create(
            store_id = self.store_a,
            name = "Milk",
            brand = "Horizon",
            price = 3.50,
            availability = 10
        )

        GroceryItem.objets.create(
            store_id = self.store_b,
            name = "Milk",
            brand = "Great Value",
            price = 3.50,
            availability = 20
        )

    def test_switch_store_shows_correct_data(self):
        """User switches from Store A to Store B"""
        url = f"/api/grocery-items/by-store/{self.store_b.id}/"
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("Now viewing prices from", response.data["message"])
        self.assertEqual(response.data["store_selected"], self.store_b.name)
        self.asserGreater(len(response.data["data"]), 0)

    def test_show_cpnfirmation_on_store_change(self):
        """Ensure the confirmation message appears when switching stores"""
        url = f"/api/grocery_items/by-store/{self.store_a.id}/"
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["store_selected"], "Harris Teeter")
        self.assertIn("Now viewing prices from", response.data["message"])

    def test_score_with_no_data(self):
        """Selecting a store that has no price data"""
        url = f"/api/grocery-items/by-store/{self.store_empty.id}/"
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("Price data for", response.data["message"])
        self.assertIn("Previous store data remains visible", str(response.data))
    
    def test_invalid_store(self):
        """Store ID does not exist"""
        url = "/api/grocery-items/by-store/999/"
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertIn("does not exist", response.data["message"])

    def test_default_store_view(self):
        """Default behavior when no store is selected"""
        url = "/api/grocery-items/"
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)