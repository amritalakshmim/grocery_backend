from django.contrib import admin
from .models import Cart, CartItem

# Register your models here.
class CartItemInline(admin.TabularInline):
    
    model = CartItem
    extra = 0
    
    readonly_fields = (
        "subtotal",
        "created_at",
        "updated_at",
        
    ) 

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    
    list_display = (
        "id",
        "total_quantity",
        "total_price",
        "created_at",
        "updated_at"
    )
    
    readonly_fields = (
        "token_hash",
        "created_at",
        "updated_at"
    )
    
    inlines = [CartItemInline]
    
    def has_add_permission(self, request):
        return False
    
@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    
    list_display = (
        "id",
        "cart",
        "product",
        "quantity",
        "subtotal"
    )
    
    list_filter = (
        "created_at",
        "updated_at"
    )
    
    search_fields = (
        "product__name",
    )