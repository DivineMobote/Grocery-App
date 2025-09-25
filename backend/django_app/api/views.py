from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.decorators import action  # Added for @action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q  # Added for Q
from .models import Store, GroceryItem
from .serializers import StoreSerializers, GroceryItemSerializers

# Create your views here.
class StoreViewSet(viewsets.ModelViewSet):
    queryset = Store.objects.all()
    serializer_class = StoreSerializers

class GroceryItemViewSet(viewsets.ModelViewSet):
    queryset = GroceryItem.objects.all()
    serializer_class = GroceryItemSerializers


    @action(detail=False, methods=['get'])
    def search(self, request):
        query = request.query_params.get('q', '')  # Get search query from URL (e.g., ?q=milk)
        if query:
            # Case-insensitive search on name and brand
            items = GroceryItem.objects.filter(
                Q(name__icontains=query) | Q(brand__icontains=query)
            )
        else:
            # Return all items if no query
            items = GroceryItem.objects.all()
        
        serializer = self.get_serializer(items, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
