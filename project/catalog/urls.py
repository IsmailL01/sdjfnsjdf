
from django.urls import path

from . import views

urlpatterns = [
    path("products/", views.products_view, name="products"),
    path("catalog/", views.ProductListView.as_view(), name="product_list"),
    path("catalog/add/", views.ProductCreateView.as_view(), name="product_create"),
    path(
        "catalog/<int:pk>/edit/",
        views.ProductUpdateView.as_view(),
        name="product_update",
    ),
    path(
        "catalog/<int:pk>/delete/",
        views.ProductDeleteView.as_view(),
        name="product_delete",
    ),
    path(
        "catalog/<int:pk>/",
        views.ProductDetailView.as_view(),
        name="product_detail",
    ),
    path("categories/", views.CategoryListView.as_view(), name="category_list"),
    path(
        "categories/<int:pk>/",
        views.CategoryDetailView.as_view(),
        name="category_detail",
    ),
    path("categories/add/", views.CategoryCreateView.as_view(), name="category_create"),
    path(
        "categories/<int:pk>/edit/",
        views.CategoryUpdateView.as_view(),
        name="category_update",
    ),
    path(
        "categories/<int:pk>/delete/",
        views.CategoryDeleteView.as_view(),
        name="category_delete",
    ),
    path("brands/", views.BrandListView.as_view(), name="brand_list"),
    path(
        "brands/<int:pk>/",
        views.BrandDetailView.as_view(),
        name="brand_detail",
    ),
    path("brands/add/", views.BrandCreateView.as_view(), name="brand_create"),
    path(
        "brands/<int:pk>/edit/",
        views.BrandUpdateView.as_view(),
        name="brand_update",
    ),
    path(
        "brands/<int:pk>/delete/",
        views.BrandDeleteView.as_view(),
        name="brand_delete",
    ),
    path("shops/", views.ShopListView.as_view(), name="shop_list"),
    path(
        "shops/<int:pk>/",
        views.ShopDetailView.as_view(),
        name="shop_detail",
    ),
    path("shops/add/", views.ShopCreateView.as_view(), name="shop_create"),
    path(
        "shops/<int:pk>/edit/",
        views.ShopUpdateView.as_view(),
        name="shop_update",
    ),
    path(
        "shops/<int:pk>/delete/",
        views.ShopDeleteView.as_view(),
        name="shop_delete",
    ),
    path("promos/", views.PromoCampaignListView.as_view(), name="promo_list"),
    path(
        "promos/<int:pk>/",
        views.PromoCampaignDetailView.as_view(),
        name="promo_detail",
    ),
    path("materials/", views.MaterialListView.as_view(), name="material_list"),
    path("reviews/", views.ReviewListView.as_view(), name="review_list"),
    path("reviews/add/", views.ReviewCreateView.as_view(), name="review_create"),
    path(
        "reviews/<int:pk>/edit/",
        views.ReviewUpdateView.as_view(),
        name="review_update",
    ),
    path(
        "reviews/<int:pk>/delete/",
        views.ReviewDeleteView.as_view(),
        name="review_delete",
    ),
]
