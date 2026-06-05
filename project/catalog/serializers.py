

from rest_framework import serializers

from .models import (
    Brand,
    Category,
    Manufacturer,
    Material,
    Product,
    PromoCampaign,
    Review,
    Shop,
)


class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = "__all__"


class BrandSerializer(serializers.ModelSerializer):

    class Meta:
        model = Brand
        fields = "__all__"


class ManufacturerSerializer(serializers.ModelSerializer):

    class Meta:
        model = Manufacturer
        fields = "__all__"


class MaterialSerializer(serializers.ModelSerializer):

    class Meta:
        model = Material
        fields = "__all__"


class ShopSerializer(serializers.ModelSerializer):

    class Meta:
        model = Shop
        fields = "__all__"


class ProductSerializer(serializers.ModelSerializer):


    class Meta:
        model = Product
        fields = "__all__"


class ReviewSerializer(serializers.ModelSerializer):



    class Meta:
        model = Review
        fields = "__all__"


class PromoCampaignSerializer(serializers.ModelSerializer):


    class Meta:
        model = PromoCampaign
        fields = "__all__"
