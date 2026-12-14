from django.contrib import admin
from .models import Product

# Register your models here.
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    
    list_display = (
        'id',
        'name',
        'price',
        'stock',
        'is_available',
    )
    
    list_filter = ('is_available',)
    
    search_fields = ('name',)
    
    list_editable = (
        'price',
        'stock',
        'is_available',
    )
    
    ordering = ('id',)
    
    readonly_fields = (
        'created_at',
        'updated_at',
    )