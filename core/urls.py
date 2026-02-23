from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from core.views import ProductViewSet, InventoryViewSet, DealerViewSet, OrderViewSet

router = DefaultRouter()
router.register(r'products', ProductViewSet)
router.register(r'inventory', InventoryViewSet)
router.register(r'dealers', DealerViewSet)
router.register(r'orders', OrderViewSet)

urlpatterns = [
    path('',include(router.urls))
]

