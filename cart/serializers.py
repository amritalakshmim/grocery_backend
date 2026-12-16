from rest_framework import serializers

from .models import Cart, CartItem
from products.models import Product
from products.serializers import ProductSerializer

class CartItemSerializer(serializers.ModelSerializer):

    product = ProductSerializer(read_only=True)

    subtotal = serializers.DecimalField(max_digits=20, decimal_places=2, read_only=True)

    class Meta:
        model = CartItem

        fields = [
            "id",
            "product",
            "quantity",
            "subtotal",
        ]

class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)

    total_quantity = serializers.IntegerField(read_only=True)

    total_price = serializers.DecimalField(max_digits=20, decimal_places=2, read_only=True)

    class Meta:
        model = Cart

        fields = [
            "id",
            "items",
            "total_quantity",
            "total_price",
            "created_at",
            "updated_at",
        ]

class AddCartItemSerializer(serializers.Serializer):
    product_id = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.filter(
            is_available=True
        ),
        source="product"
    )

    quantity = serializers.IntegerField(
        min_value=1,
        default=1
    )

class UpdateCartItemSerializer(serializers.Serializer):
    quantity = serializers.IntegerField(
        min_value=0
    )