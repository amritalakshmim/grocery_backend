import secrets
import hashlib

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