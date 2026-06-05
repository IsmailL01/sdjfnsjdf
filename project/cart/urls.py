
from django.urls import path

from . import views

urlpatterns = [
    path("cart/", views.cart_view, name="cart"),
    path("cart/add/<int:product_id>/", views.cart_add, name="cart_add"),
    path("cart/remove/<int:product_id>/", views.cart_remove, name="cart_remove"),
    path("cart-mock/", views.CartMockView.as_view(), name="cart_mock"),
    path("cart/checkout/", views.checkout, name="checkout"),
    path("cart/orders/", views.order_list, name="order_list"),
    path("cart/orders/<int:pk>/", views.order_detail, name="order_detail"),
]
