from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StoreViewSet, GroceryItemViewSet

router = DefaultRouter()
router.register(r'stores', StoreViewSet)
router.register(r'grocery-items', GroceryItemViewSet)


urlpatterns = [
    path('api/', include(router.urls))
]