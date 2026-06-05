

from django import forms

from .models import Brand, Category, Material, Product, Review, Shop


class CategoryForm(forms.ModelForm):


    class Meta:
        model = Category
        fields = ["name", "icon", "description"]


class BrandForm(forms.ModelForm):


    class Meta:
        model = Brand
        fields = ["name", "logo", "country", "founded_year"]


class ShopForm(forms.ModelForm):


    class Meta:
        model = Shop
        fields = ["name", "address", "phone", "photo", "working_hours"]


class ProductForm(forms.ModelForm):
 

    class Meta:
        model = Product
        fields = [
            "name",
            "description",
            "price",
            "image",
            "category",
            "brand",
            "manufacturer",
            "materials",
        ]
        widgets = {
            "materials": forms.CheckboxSelectMultiple(),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["product", "author_name", "rating", "text"]
        widgets = {
            "rating": forms.NumberInput(
                attrs={"min": 1, "max": 5, "class": "form-control"}
            ),
        }
