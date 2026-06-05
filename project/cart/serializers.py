



from rest_framework import serializers

from .models import Order, OrderItem


class OrderItemSerializer(serializers.ModelSerializer):
    


    

    class Meta:
        model = OrderItem
        fields = ["id", "order", "product", "price", "quantity", "line_total"]
        read_only_fields = ["line_total"]

    def validate_order(self, order):
        
        request = self.context.get("request")
        if request is None:
            return order
        user = request.user
        if user.is_authenticated and not user.is_staff and order.user_id != user.id:
            raise serializers.ValidationError(
                "Нельзя прикрепить позицию к чужому заказу."
            )
        return order


class OrderSerializer(serializers.ModelSerializer):
    
    

    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = ["id", "user", "created_at", "total", "items"]
        read_only_fields = ["user", "created_at"]
