from django.urls import path

from .views import (
    CreateCartAPIView,
    CartDetailAPIView,
    AddCartItemAPIView,
    CartItemDetailAPIView,
    ClearCartAPIView,
)


urlpatterns = [
    path(
        "create/",
        CreateCartAPIView.as_view(),
        name="cart-create"
    ),

    path(
        "",
        CartDetailAPIView.as_view(),
        name="cart-detail"
    ),

    path(
        "items/",
        AddCartItemAPIView.as_view(),
        name="cart-item-add"
    ),

    path(
        "items/<int:pk>/",
        CartItemDetailAPIView.as_view(),
        name="cart-item-detail"
    ),

    path(
        "clear/",
        ClearCartAPIView.as_view(),
        name="cart-clear"
    )
]
