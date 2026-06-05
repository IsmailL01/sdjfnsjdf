
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import DetailView, ListView
from django.views.generic.edit import CreateView, DeleteView, UpdateView

from .forms import BrandForm, CategoryForm, ProductForm, ReviewForm, ShopForm
from .models import Brand, Category, Material, Product, PromoCampaign, Review, Shop


class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):


    def test_func(self):
        return self.request.user.is_staff


def products_view(request):




    products = Product.objects.all()
    return render(request, "catalog/products.html", {"products": products})


class ProductListView(ListView):


   


    model = Product
    template_name = "catalog/product_list.html"
    context_object_name = "products"
    queryset = Product.objects.select_related("category", "brand").order_by("-id")


class ProductDetailView(DetailView):


    


    model = Product
    template_name = "catalog/product_detail.html"
    context_object_name = "product"
    queryset = (
        Product.objects.select_related("category", "brand", "manufacturer")
        .prefetch_related("materials", "reviews")
    )


class CategoryListView(ListView):





    model = Category
    template_name = "catalog/category_list.html"
    context_object_name = "categories"
    queryset = Category.objects.all().order_by("name")


class CategoryDetailView(DetailView):





    model = Category
    template_name = "catalog/category_detail.html"
    context_object_name = "category"
    queryset = Category.objects.prefetch_related("products")


class BrandListView(ListView):


    model = Brand
    template_name = "catalog/brand_list.html"
    context_object_name = "brands"
    queryset = Brand.objects.all().order_by("name")


class BrandDetailView(DetailView):





    model = Brand
    template_name = "catalog/brand_detail.html"
    context_object_name = "brand"
    queryset = Brand.objects.prefetch_related("products")


class ShopListView(ListView):


    model = Shop
    template_name = "catalog/shop_list.html"
    context_object_name = "shops"
    queryset = Shop.objects.all().order_by("name")


class ShopDetailView(DetailView):


    model = Shop
    template_name = "catalog/shop_detail.html"
    context_object_name = "shop"


class PromoCampaignListView(ListView):


    model = PromoCampaign
    template_name = "catalog/promo_list.html"
    context_object_name = "promos"
    queryset = PromoCampaign.objects.all().order_by("-start_date")


class PromoCampaignDetailView(DetailView):


    model = PromoCampaign
    template_name = "catalog/promo_detail.html"
    context_object_name = "promo"
    queryset = PromoCampaign.objects.prefetch_related("products")


class MaterialListView(ListView):


    model = Material
    template_name = "catalog/material_list.html"
    context_object_name = "materials"
    queryset = Material.objects.all().order_by("name")


class ReviewListView(ListView):


    model = Review
    template_name = "catalog/review_list.html"
    context_object_name = "reviews"
    queryset = Review.objects.select_related("product").order_by("-created_at")


class CategoryCreateView(StaffRequiredMixin, CreateView):





    model = Category
    form_class = CategoryForm
    template_name = "catalog/category_form.html"
    success_url = reverse_lazy("category_list")


class CategoryUpdateView(StaffRequiredMixin, UpdateView):





    model = Category
    form_class = CategoryForm
    template_name = "catalog/category_form.html"
    success_url = reverse_lazy("category_list")


class CategoryDeleteView(StaffRequiredMixin, DeleteView):




    model = Category
    template_name = "catalog/category_confirm_delete.html"
    success_url = reverse_lazy("category_list")


class BrandCreateView(StaffRequiredMixin, CreateView):


  


    model = Brand
    form_class = BrandForm
    template_name = "catalog/brand_form.html"
    success_url = reverse_lazy("brand_list")


class BrandUpdateView(StaffRequiredMixin, UpdateView):




    model = Brand
    form_class = BrandForm
    template_name = "catalog/brand_form.html"
    success_url = reverse_lazy("brand_list")


class BrandDeleteView(StaffRequiredMixin, DeleteView):





    model = Brand
    template_name = "catalog/brand_confirm_delete.html"
    success_url = reverse_lazy("brand_list")


class ShopCreateView(StaffRequiredMixin, CreateView):





    model = Shop
    form_class = ShopForm
    template_name = "catalog/shop_form.html"
    success_url = reverse_lazy("shop_list")


class ShopUpdateView(StaffRequiredMixin, UpdateView):





    model = Shop
    form_class = ShopForm
    template_name = "catalog/shop_form.html"
    success_url = reverse_lazy("shop_list")


class ShopDeleteView(StaffRequiredMixin, DeleteView):




    model = Shop
    template_name = "catalog/shop_confirm_delete.html"
    success_url = reverse_lazy("shop_list")


class ProductCreateView(StaffRequiredMixin, CreateView):




    model = Product
    form_class = ProductForm
    template_name = "catalog/product_form.html"
    success_url = reverse_lazy("product_list")


class ProductUpdateView(StaffRequiredMixin, UpdateView):





    model = Product
    form_class = ProductForm
    template_name = "catalog/product_form.html"
    success_url = reverse_lazy("product_list")


class ProductDeleteView(StaffRequiredMixin, DeleteView):





    model = Product
    template_name = "catalog/product_confirm_delete.html"
    success_url = reverse_lazy("product_list")


class ReviewCreateView(StaffRequiredMixin, CreateView):





    model = Review
    form_class = ReviewForm
    template_name = "catalog/review_form.html"
    success_url = reverse_lazy("review_list")


class ReviewUpdateView(StaffRequiredMixin, UpdateView):





    model = Review
    form_class = ReviewForm
    template_name = "catalog/review_form.html"
    success_url = reverse_lazy("review_list")


class ReviewDeleteView(StaffRequiredMixin, DeleteView):





    model = Review
    template_name = "catalog/review_confirm_delete.html"
    success_url = reverse_lazy("review_list")
