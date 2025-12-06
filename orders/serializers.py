from rest_framework import serializers
from .models import Order, OrderItem


class OrderItemSerializer(serializers.ModelSerializer):
    total_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = OrderItem
        fields = ('id', 'product_name', 'product_price', 'quantity', 'total_price')
        read_only_fields = ('id', 'product_name', 'product_price', 'total_price')


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Order
        fields = ('id', 'invoice_number', 'user', 'status', 'total_amount', 'items', 'created_at', 'updated_at')
        read_only_fields = ('id', 'invoice_number', 'user', 'total_amount', 'created_at', 'updated_at')


class OrderListSerializer(serializers.ModelSerializer):
    items_count = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = ('id', 'invoice_number', 'status', 'total_amount', 'items_count', 'created_at')
        read_only_fields = ('id', 'invoice_number', 'total_amount', 'created_at')

    def get_items_count(self, obj):
        return obj.items.count()
