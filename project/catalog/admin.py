
from django.contrib import admin
from django.utils.html import format_html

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


class ReviewInline(admin.TabularInline):


    model = Review
    extra = 0
    fields = ("author_name", "rating", "text", "created_at")
    readonly_fields = ("created_at",)
    can_delete = True
    show_change_link = True


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):


    list_display = ("id", "name", "price", "image_preview", "category", "brand")
    list_display_links = ("id", "name")
    search_fields = ("name", "description")
    list_filter = ("category", "brand", "manufacturer")
    autocomplete_fields = ("category", "brand", "manufacturer")
    filter_horizontal = ("materials",)
    readonly_fields = ("image_preview",)
    list_per_page = 25
    inlines = [ReviewInline]
    fieldsets = (
        (None, {"fields": ("name", "description", "price")}),
        ("Изображение", {"fields": ("image", "image_preview")}),
        ("Связи", {"fields": ("category", "brand", "manufacturer", "materials")}),
    )

    @admin.display(description="Превью")
    def image_preview(self, obj):
        if not obj.image:
            return "—"
        return format_html(
            '<img src="{}" style="max-height: 60px; max-width: 90px; object-fit: cover;" />',
            obj.image.url,
        )


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "icon_preview")
    list_display_links = ("id", "name")
    search_fields = ("name", )
    readonly_fields = ("icon_preview",)
    list_per_page = 25

    @admin.display(description="Иконка")
    def icon_preview(self, obj):
        if not obj.icon:
            return "—"
        return format_html(
            '<img src="{}" style="max-height: 50px; max-width: 50px; object-fit: contain;" />',
            obj.icon.url,
        )


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "country", "logo_preview")
    list_display_links = ("id", "name")
    search_fields = ("name", "country")
    list_filter = ("country",)
    readonly_fields = ("logo_preview",)
    list_per_page = 25
    fieldsets = (
        (None, {"fields": ("name", "country", "founded_year")}),
        ("Логотип", {"fields": ("logo", "logo_preview")}),
    )

    @admin.display(description="Логотип")
    def logo_preview(self, obj):
        if not obj.logo:
            return "—"
        return format_html(
            '<img src="{}" style="max-height: 50px; max-width: 80px; object-fit: contain;" />',
            obj.logo.url,
        )


@admin.register(Manufacturer)
class ManufacturerAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "country", "website")
    list_display_links = ("id", "name")
    search_fields = ("name", "country")
    list_filter = ("country",)
    list_per_page = 25


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    list_display_links = ("id", "name")
    search_fields = ("name",)
    list_per_page = 25


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("id", "product", "author_name", "rating", "created_at")
    list_display_links = ("id", "author_name")
    search_fields = ("author_name", "text", "product__name")
    list_filter = ("rating", "created_at")
    autocomplete_fields = ("product",)
    readonly_fields = ("created_at",)
    list_per_page = 25
    fieldsets = (
        (None, {"fields": ("author_name", "rating", "text")}),
        ("Связи", {"fields": ("product",)}),
        ("Метаданные", {"fields": ("created_at",)}),
    )


@admin.register(PromoCampaign)
class PromoCampaignAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "start_date",
        "end_date",
        "discount_percent",
        "banner_preview",
    )
    list_display_links = ("id", "title")
    search_fields = ("title",)
    list_filter = ("start_date", "end_date", "discount_percent")
    filter_horizontal = ("products",)
    readonly_fields = ("banner_preview",)
    list_per_page = 25
    fieldsets = (
        (None, {"fields": ("title", "description", "discount_percent")}),
        ("Период", {"fields": ("start_date", "end_date")}),
        ("Баннер", {"fields": ("banner", "banner_preview")}),
        ("Связи", {"fields": ("products",)}),
    )

    @admin.display(description="Баннер")
    def banner_preview(self, obj):
        if not obj.banner:
            return "—"
        return format_html(
            '<img src="{}" style="max-height: 60px; max-width: 120px; object-fit: cover;" />',
            obj.banner.url,
        )


@admin.register(Shop)
class ShopAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "address", "phone", "photo_preview")
    list_display_links = ("id", "name")
    search_fields = ("name", "address")
    readonly_fields = ("photo_preview",)
    list_per_page = 25
    fieldsets = (
        (None, {"fields": ("name", "address", "phone", "working_hours")}),
        ("Фото", {"fields": ("photo", "photo_preview")}),
    )

    @admin.display(description="Фото")
    def photo_preview(self, obj):
        if not obj.photo:
            return "—"
        return format_html(
            '<img src="{}" style="max-height: 60px; max-width: 90px; object-fit: cover;" />',
            obj.photo.url,
        )
