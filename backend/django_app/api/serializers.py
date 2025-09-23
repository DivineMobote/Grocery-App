from rest_framework import serializers
from .models import GroceryItem, Store

class StoreSerializers(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = '__all__'

class GroceryItemSerializers(serializers.ModelSerializer):
    class Meta:
        model = GroceryItem
        fields = '__all__'
