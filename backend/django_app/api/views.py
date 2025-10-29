from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.decorators import action  # Added for @action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q  # Added for Q
from .models import Store, GroceryItem, Item
from .serializers import StoreSerializers, GroceryItemSerializers, GroceryListSerializer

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
    
    @action(detail = False, methods = ['get'], url_path = 'by-store/(?P<store_id>[^/.]+)')
    def by_store(self, request, store_id = None):
        """
        Display grocery items filtered by selected store.
        Example: /api/grocery-items/by-store/1/
        """
        try:
            store = Store.objects.get(pk = store_id)
        except Store.DoesNotExist:
            return Response(
                {"Message": "Selected store does not exist."},
                status = status.HTTP_404_NOT_FOUND
            )
        items = GroceryItem.objects.filter(store_id = store)

        if not items.exists():
            return Response(
                {
                    "Message": f"Price data for {store.name} is not available.", 
                    "store_selected": store.name,
                    "data": "Previous store data remains visible."
                },
                status = status.HTTP_200_OK
            )
        
        serializer = self.get_serializer(items, many = True)
        return Response(
            {
                "Message": f"Now viewing prices from {store.name}.",
                "store_selected": store.name,
                "data": serializer.data
            },
            status = status.HTTP_200_OK
        )

 
class SortListView(APIView):
    queryset = Store.objects.all()

    def post(self, request):
        serializer = GroceryListSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        items = serializer.validated_data['items']

        store_totals = []

        for store in Store.objects.all():
            total = 0
            missing_items = False 

            for item_name in items:
                try:
                    item = Item.objects.get(name=item_name)
                    grocery_item = GroceryItem.objects.get(store_id=store.id, item_id=item.id)
                    total += grocery_item.price
                except(GroceryItem.DoesNotExist):
                    missing_items = True
                    break
            
            if not missing_items:
                store_totals.append({
                    'store': store.name,
                    'address': store.address,
                    'total_price': total
                })

        sorted_totals = sorted(store_totals, key=lambda x: x['total_price'])
        return Response(sorted_totals)