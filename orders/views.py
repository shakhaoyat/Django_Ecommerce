from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.db import transaction
from .models import Order, OrderItem
from .serializers import OrderSerializer, OrderListSerializer
from cart.models import Cart


class OrderViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = OrderSerializer

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.action == 'list':
            return OrderListSerializer
        return OrderSerializer

    @action(detail=False, methods=['post'])
    def place_order(self, request):
        """Place order from cart items"""
        cart = get_object_or_404(Cart, user=request.user)

        # Check if cart is empty
        if not cart.items.exists():
            return Response({
                'error': 'Cart is empty. Cannot place order.'
            }, status=status.HTTP_400_BAD_REQUEST)

        # Validate stock availability for all items
        for cart_item in cart.items.all():
            if cart_item.quantity > cart_item.product.stock:
                return Response({
                    'error': f'Insufficient stock for {cart_item.product.name}. Only {cart_item.product.stock} available.'
                }, status=status.HTTP_400_BAD_REQUEST)

        # Create order with transaction to ensure atomicity
        try:
            with transaction.atomic():
                # Calculate total amount
                total_amount = cart.subtotal

                # Create order
                order = Order.objects.create(
                    user=request.user,
                    total_amount=total_amount
                )

                # Create order items and deduct stock
                for cart_item in cart.items.all():
                    # Create order item
                    OrderItem.objects.create(
                        order=order,
                        product=cart_item.product,
                        product_name=cart_item.product.name,
                        product_price=cart_item.product.price,
                        quantity=cart_item.quantity
                    )

                    # Deduct stock
                    product = cart_item.product
                    product.stock -= cart_item.quantity
                    product.save()

                # Clear cart after successful order
                cart.items.all().delete()

                serializer = OrderSerializer(order)
                return Response({
                    'message': 'Order placed successfully',
                    'order': serializer.data
                }, status=status.HTTP_201_CREATED)

        except Exception as e:
            return Response({
                'error': f'Failed to place order: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def list(self, request):
        """View order history"""
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            'total_orders': queryset.count(),
            'orders': serializer.data
        })

    def retrieve(self, request, pk=None):
        """View order details"""
        order = self.get_object()
        serializer = self.get_serializer(order)
        return Response(serializer.data)
