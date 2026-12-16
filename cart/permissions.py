from rest_framework.permissions import BasePermission

from .models import Cart
from .utils import hash_cart_token

class HasValidCardToken(BasePermission):

    message = "Invalid or missing cart token."

    def has_permission(self, request, view):
        token = request.headers.get("X-Cart-Token")

        if not token or len(token) != 43:
            return False

        token_hash = hash_cart_token(token)

        try:
            request.cart = Cart.objects.get(
                token_hash=token_hash
            )

            return True

        except Cart.DoesNotExist:
            return False
