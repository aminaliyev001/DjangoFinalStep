from rest_framework import serializers
from .models import Product, Customer, Order, OrderItem

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id','name','slug','sku','price','qty_in_stock','is_active','created_at','updated_at']
        read_only_fields = ['id','slug','created_at','updated_at']

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['id','full_name','email','phone','created_at']
        read_only_fields = ['id','created_at']

class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.ReadOnlyField(source='product.name')
    class Meta:
        model = OrderItem
        fields = ['id','product','product_name','qty','unit_price','line_total']
        read_only_fields = ['id','line_total']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)
    customer_name = serializers.ReadOnlyField(source='customer.full_name')

    class Meta:
        model = Order
        fields = ['id','customer','customer_name','status','total','created_at','updated_at','items']
        read_only_fields = ['id','total','created_at','updated_at']

    def create(self, validated_data):
        items = validated_data.pop('items', [])
        order = Order.objects.create(**validated_data)
        for it in items:
            OrderItem.objects.create(order=order, **it)
        order.save()
        return order

    def update(self, instance, validated_data):
        items = validated_data.pop('items', None)
        for k,v in validated_data.items():
            setattr(instance, k, v)
        instance.save()
        if items is not None:
            instance.items.all().delete()
            for it in items:
                OrderItem.objects.create(order=instance, **it)
            instance.save()
        return instance