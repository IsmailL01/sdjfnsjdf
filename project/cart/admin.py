
from django.contrib import admin

from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    readonly_fields = ("product", "price", "quantity")
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = ("id", "user", "created_at", "total")
    readonly_fields = ("created_at",)
    inlines = [OrderItemInline]
    list_filter = ("created_at",)
    search_fields = ("user__username",)
