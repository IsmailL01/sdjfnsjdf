
from django.conf import settings
from django.db import models


class Order(models.Model):




    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="orders",
        verbose_name="Пользователь",
    )
    created_at = models.DateTimeField("Создан", auto_now_add=True)
    total = models.DecimalField(
        "Сумма заказа",
        max_digits=12,
        decimal_places=2,
    )

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Заказ #{self.pk} — {self.user}"


class OrderItem(models.Model):


    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name="Заказ",
    )
    product = models.ForeignKey(
        "catalog.Product",
        on_delete=models.PROTECT,
        verbose_name="Товар",
    )
    price = models.DecimalField(
        "Цена на момент заказа",
        max_digits=10,
        decimal_places=2,
    )
    quantity = models.PositiveIntegerField("Количество", default=1)

    class Meta:
        verbose_name = "Позиция заказа"
        verbose_name_plural = "Позиции заказа"
        ordering = ["id"]

    def __str__(self):
        return f"{self.product.name} × {self.quantity}"

    @property
    def line_total(self):
    
        return self.price * self.quantity
