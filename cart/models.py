from decimal import Decimal

from django.db import models
from django.core.validators import MinValueValidator
from products.models import Product

# Create your models here.
class Cart(models.Model):
    
    token_hash = models.CharField(
        max_length=64,
        unique=True,
        editable=False
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True
    )
    
    updated_at = models.DateTimeField(
        auto_now=True
    )
    
    def __str__(self):
        return f"Cart {self.id}"
    
    @property
    def total_quantity(self):
        return sum(
            item.quantity
            for item in self.items.all()
        )
        
    @property
    def total_price(self):
        return sum(
            (item.subtotal for item in self.items.all()),
            Decimal("0.00")
        )
            
class CartItem(models.Model):
    
    cart = models.ForeignKey(
        Cart,
        on_delete=models.CASCADE,
        related_name="items"
    )
    
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="cart_items"
    )
    
    quantity = models.PositiveIntegerField(
        default=1, 
        validators=[MinValueValidator(1)]
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True
    )
    
    updated_at = models.DateTimeField(
        auto_now=True
    )
    
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["cart", "product"],
                name="unique_product_per_cart"
            ),
            models.CheckConstraint(
                condition=models.Q(quantity__gte=1),
                name="cart_quantity_at_least_one"
            )
        ]
        
    def __str__(self):
        return f"{self.product.name} x {self.quantity}"
    
    @property 
    def subtotal(self):
        return self.product.price * self.quantity