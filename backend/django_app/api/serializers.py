from rest_framework import serializers
from .models import GroceryItem, Store, Item

class StoreSerializers(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = '__all__'

class GroceryItemSerializers(serializers.ModelSerializer):
    price_display = serializers.SerializerMethodField()
    availability_display = serializers.SerializerMethodField()

    class Meta:
        model = GroceryItem
        fields = '__all__'

    def get_price_display(self, obj):
        return obj.price if obj.price is not None else "Not available"
    
    def get_availability_display(self, obj):
        if obj.availability is None:
            return "Not available"
        elif obj.availability == 0:
            return "Out of Stock"
        else:
            return f"In Stock ({obj.availability})"
    

class GroceryListSerializer(serializers.Serializer):
    items = serializers.ListField(child=serializers.CharField())


class ItemSerializer(serializers.ModelSerializer):
    model = Item
    fiels = '__all__'

    class Meta:
        model = Item
        fields = '__all__'