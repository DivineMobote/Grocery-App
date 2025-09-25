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

    def get_queryset(self):
        """
        Handle sorting for the list endpoint (/api/grocery-items/).
        Supports ?sort=brand for ascending or ?sort=-brand for descending.
        """
        queryset = super().get_queryset()
        sort = self.request.query_params.get('sort', None)
        if sort == 'brand':
            queryset = queryset.order_by('brand')
        elif sort == '-brand':
            queryset = queryset.order_by('-brand')
        elif sort == 'price':
            queryset = queryset.order_by('price')
        elif sort == '-price':
            queryset = queryset.order_by('-price')
        return queryset

    @action(detail=False, methods=['get'])
    def search(self, request):
        """
        Search grocery items by name or brand with optional sorting.
        Example: /api/grocery-items/search/?q=milk&sort=brand
        """
        query = request.query_params.get('q', '')
        sort = request.query_params.get('sort', None)
        
        if query:
            items = GroceryItem.objects.filter(
                Q(name__icontains=query) | Q(brand__icontains=query)
            )
        else:
            items = GroceryItem.objects.all()
        
        # Apply sorting if specified
        if sort == 'brand':
            items = items.order_by('brand')
        elif sort == '-brand':
            items = items.order_by('-brand')
        elif sort == 'price':
            items = items.order_by('price')
        elif sort == '-price':
            items = items.order_by('-price')
        
        serializer = self.get_serializer(items, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)