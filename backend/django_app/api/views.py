from django.shortcuts import render
from rest_framework import viewsets
from .models import Store, GroceryItem
from .serializers import StoreSerializers, GroceryItemSerializers

# Create your views here.
class StoreViewSet(viewsets.ModelViewSet):
    queryset = Store.objects.all()
    serializer_class = StoreSerializers

class GroceryItemViewSet(viewsets.ModelViewSet):
    queryset = GroceryItem.objects.all()
    serializer_class = GroceryItemSerializers