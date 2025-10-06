from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import Product, Customer, Order
from .serializers import ProductSerializer, CustomerSerializer, OrderSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by('-created_at')
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    search_fields = ['name','sku','slug']
    ordering_fields = ['price','created_at','updated_at']

class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all().order_by('-created_at')
    serializer_class = CustomerSerializer
    permission_classes = [AllowAny]
    search_fields = ['full_name','email','phone']
    ordering_fields = ['created_at']

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.select_related('customer').prefetch_related('items').order_by('-created_at')
    serializer_class = OrderSerializer
    permission_classes = [AllowAny]
    search_fields = ['customer__full_name','status']
    ordering_fields = ['created_at','total']