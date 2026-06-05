

from rest_framework import permissions, viewsets
from rest_framework.exceptions import PermissionDenied

from .models import Order, OrderItem
from .serializers import OrderItemSerializer, OrderSerializer


class OrderViewSet(viewsets.ModelViewSet):
 
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    search_fields = ["user__username"]
    ordering_fields = ["created_at", "total", "id"]

    def get_queryset(self):
       
        user = self.request.user
        if user.is_staff:
            return Order.objects.all()
        return Order.objects.filter(user=user)

    def perform_create(self, serializer):
     
        serializer.save(user=self.request.user)


class OrderItemViewSet(viewsets.ModelViewSet):
 

 

    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer
    permission_classes = [permissions.IsAuthenticated]
    search_fields = ["product__name"]
    ordering_fields = ["price", "quantity", "id"]

    def get_queryset(self):
     
        user = self.request.user
        if user.is_staff:
            return OrderItem.objects.all()
        return OrderItem.objects.filter(order__user=user)

    def _assert_owns_target_order(self, serializer):
     

 
     
        order = serializer.validated_data.get("order")
        if order is None:
            return
        user = self.request.user
        if not user.is_staff and order.user_id != user.id:
            raise PermissionDenied(
                "Нельзя прикрепить позицию к чужому заказу."
            )

    def perform_create(self, serializer):
     
        self._assert_owns_target_order(serializer)
        serializer.save()

    def perform_update(self, serializer):
     


     
        self._assert_owns_target_order(serializer)
        serializer.save()
