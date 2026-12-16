import secrets
import hashlib

from django.utils import timezone

from .models import Cart

def generate_cart_token():
    return secrets.token_urlsafe(32)

def hash_cart_token(token):
    return hashlib.sha256(
        token.encode("utf-8")
    ).hexdigest()
    
def create_guest_cart():
    token = generate_cart_token()
    
    cart = Cart.objects.create(
        token_hash=hash_cart_token(token)
    )
    
    return cart, token

def get_cart_with_items(cart_id):

    return Cart.objects.prefetch_related(
        "items__product"
    ).get(pk=cart_id)

def touch_cart(cart):

    Cart.objects.filter(pk=cart.pk).update(
        updated_at=timezone.now()
    )