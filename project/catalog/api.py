

from rest_framework import viewsets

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
from .serializers import (
    BrandSerializer,
    CategorySerializer,
    ManufacturerSerializer,
    MaterialSerializer,
    ProductSerializer,
    PromoCampaignSerializer,
    ReviewSerializer,
    ShopSerializer,
)


class CategoryViewSet(viewsets.ModelViewSet):

    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    search_fields = ["name", "description"]
    ordering_fields = ["name", "id"]


class BrandViewSet(viewsets.ModelViewSet):

    queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    search_fields = ["name", "country"]
    ordering_fields = ["name", "founded_year", "id"]


class ManufacturerViewSet(viewsets.ModelViewSet):

    queryset = Manufacturer.objects.all()
    serializer_class = ManufacturerSerializer
    search_fields = ["name", "country"]
    ordering_fields = ["name", "id"]


class MaterialViewSet(viewsets.ModelViewSet):

    queryset = Material.objects.all()
    serializer_class = MaterialSerializer
    search_fields = ["name", "description"]
    ordering_fields = ["name", "id"]


class ShopViewSet(viewsets.ModelViewSet):

    queryset = Shop.objects.all()
    serializer_class = ShopSerializer
    search_fields = ["name", "address"]
    ordering_fields = ["name", "id"]


class ProductViewSet(viewsets.ModelViewSet):


    queryset = Product.objects.select_related(
        "category", "brand", "manufacturer"
    ).prefetch_related("materials")
    serializer_class = ProductSerializer
    search_fields = ["name", "description"]
    ordering_fields = ["id", "name", "price"]


class ReviewViewSet(viewsets.ModelViewSet):

    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    search_fields = ["author_name", "text"]
    ordering_fields = ["created_at", "rating", "id"]


class PromoCampaignViewSet(viewsets.ModelViewSet):

    queryset = PromoCampaign.objects.all()
    serializer_class = PromoCampaignSerializer
    search_fields = ["title", "description"]
    ordering_fields = ["start_date", "discount_percent", "id"]
