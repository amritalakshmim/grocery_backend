from django.db import transaction
from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.exceptions import ValidationError

from products.models import Product

from .models import Cart, CartItem

from .serializers import (
    CartSerializer,
    AddCartItemSerializer,
    UpdateCartItemSerializer
)

from .permissions import HasValidCardToken

from .utils import (
    create_guest_cart,
    get_cart_with_items,
    touch_cart,
)

# Helper function to return the updated cart
def cart_response_data(request, cart):

    updated_cart = get_cart_with_items(cart.pk)

    return CartSerializer(
        updated_cart,
        context={"request": request}
    ).data

# Helper function for stock validation
def validate_stock(product, quantity):
    if not product.is_available:
        raise ValidationError({
            "product": "This product is unavailable."
        })

    if quantity > product.stock:
        raise ValidationError({
            "quantity": (
                f"Only {product.stock} units available."
            )
        })

# Base view for guest cart endpoints
class GuestCartAPIView(APIView):

    authentication_classes = []
    permission_classes = [HasValidCardToken]

# 1. Create a new guest cart
class CreateCartAPIView(APIView):

    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self, request):
        cart, token = create_guest_cart()

        return Response(
            {
                "token": token,
                "cart": cart_response_data(request, cart)
            },
        status=status.HTTP_201_CREATED, 
        headers={"Cache-Control": "no-store"}
        )

# 2. Retrieve existing cart
class CartDetailAPIView(GuestCartAPIView):
    def get(self, request):

        return Response(
            cart_response_data(request, request.cart),
            status=status.HTTP_200_OK, 
            headers={"Cache-Control": "no-store"}
        )

# 3. Add product to cart
class AddCartItemAPIView(GuestCartAPIView):
    @transaction.atomic
    def post(self, request):
        serializer = AddCartItemSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        cart = get_object_or_404(
            Cart.objects.select_for_update(),
            pk=request.cart.pk
        )

        product = get_object_or_404(
            Product.objects.select_for_update(),
            pk=serializer.validated_data["product"].pk
        )

        quantity = serializer.validated_data["quantity"]

        item = CartItem.objects.filter(
            cart=cart,
            product=product
        ).first()

        if item:

            new_quantity = item.quantity + quantity

            validate_stock(product, new_quantity)

            item.quantity = new_quantity

            item.save(
                update_fields=["quantity", "updated_at"]
            )

            response_status = status.HTTP_200_OK

        else:
            validate_stock(product, quantity)

            CartItem.objects.create(
                cart=cart,
                product=product,
                quantity=quantity
            )

            response_status = status.HTTP_201_CREATED

        touch_cart(cart)

        return Response(
            cart_response_data(request, cart),
            status=response_status
        )

# 4. Update or remove a cart item
class CartItemDetailAPIView(GuestCartAPIView):
    @transaction.atomic
    def patch(self, request, pk):

        serializer = UpdateCartItemSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        cart = get_object_or_404(
            Cart.objects.select_for_update(),
            pk=request.cart.pk
        )

        item = get_object_or_404(
            CartItem,
            pk=pk,
            cart=cart
        )

        quantity = serializer.validated_data["quantity"]

        if quantity == 0:
            item.delete()

        else: 
            product = get_object_or_404(
                Product.objects.select_for_update(),
                pk=item.product_id
            )

            validate_stock(product, quantity)

            item.quantity = quantity

            item.save(
                update_fields=["quantity", "updated_at"]
            )

        touch_cart(cart)

        return Response(
            cart_response_data(request, cart),
            status=status.HTTP_200_OK
        )

    @transaction.atomic
    def delete(self, request, pk):

        cart = get_object_or_404(
            Cart.objects.select_for_update(),
            pk=request.cart.pk
        )

        item = get_object_or_404(
            CartItem,
            pk=pk,
            cart=cart
        )

        item.delete()

        touch_cart(cart)

        return Response(
            cart_response_data(request, cart),
            status=status.HTTP_200_OK
        )

# 5. Clear all cart items
class ClearCartAPIView(GuestCartAPIView):

    @transaction.atomic
    def delete(self, request):

        cart = get_object_or_404(
            Cart.objects.select_for_update(),
            pk=request.cart.pk
        )

        cart.items.all().delete()

        touch_cart(cart)

        return Response(
            cart_response_data(request, cart),
            status=status.HTTP_200_OK
        )