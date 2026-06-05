from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.views.generic import TemplateView

from catalog.models import Product

from .models import Order, OrderItem


def cart_view(request):

    cart = request.session.get("cart", {})

    if not cart:
        return render(
            request,
            "cart/cart.html",
            {"items": [], "total": Decimal("0.00")},
        )

    products = Product.objects.filter(pk__in=cart.keys())

    items = []
    total = Decimal("0.00")
    for product in products:
        qty = cart[str(product.pk)]
        line_total = product.price * qty
        product.qty = qty
        product.line_total = line_total
        items.append(product)
        total += line_total

    return render(request, "cart/cart.html", {"items": items, "total": total})


@login_required(login_url="signup")
@require_POST
def cart_add(request, product_id):

    product = get_object_or_404(Product, pk=product_id)

    cart = request.session.get("cart", {})
    pk_str = str(product.pk)
    cart[pk_str] = cart.get(pk_str, 0) + 1
    request.session["cart"] = cart

    return redirect("cart")


@login_required(login_url="signup")
@require_POST
def cart_remove(request, product_id):
   
    cart = request.session.get("cart", {})
    cart.pop(str(product_id), None)
    request.session["cart"] = cart

    return redirect("cart")


@login_required
@require_POST
def checkout(request):

    cart = request.session.get("cart", {})

    if not cart:
        return redirect("cart")

    products = Product.objects.filter(pk__in=cart.keys())

    with transaction.atomic():
        order = Order.objects.create(user=request.user, total=Decimal("0.00"))
        total = Decimal("0.00")

        for product in products:
            qty = int(cart[str(product.pk)])
            OrderItem.objects.create(
                order=order,
                product=product,
                price=product.price,
                quantity=qty,
            )
            total += product.price * qty

        order.total = total
        order.save(update_fields=["total"])

    request.session["cart"] = {}

    return redirect("order_detail", pk=order.pk)


@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, "cart/order_list.html", {"orders": orders})


@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, "cart/order_detail.html", {"order": order})


class CartMockView(TemplateView):

    template_name = "cart/cart_mock.html"
