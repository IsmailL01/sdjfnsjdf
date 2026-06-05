

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Category(models.Model):


    id = models.AutoField(primary_key=True)
    name = models.CharField("Название", max_length=100, unique=True)
    icon = models.ImageField(
        "Иконка", upload_to="categories/", blank=True, null=True
    )
    description = models.TextField("Описание", blank=True)

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Brand(models.Model):
   

    id = models.AutoField(primary_key=True)
    name = models.CharField("Название", max_length=100, unique=True)
    logo = models.ImageField(
        "Логотип", upload_to="brands/", blank=True, null=True
    )
    country = models.CharField("Страна", max_length=100, blank=True)
    founded_year = models.PositiveSmallIntegerField(
        "Год основания", blank=True, null=True
    )

    class Meta:
        verbose_name = "Бренд"
        verbose_name_plural = "Бренды"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Manufacturer(models.Model):

    id = models.AutoField(primary_key=True)
    name = models.CharField("Название", max_length=150, unique=True)
    country = models.CharField("Страна", max_length=100, blank=True)
    website = models.URLField("Сайт", blank=True)

    class Meta:
        verbose_name = "Производитель"
        verbose_name_plural = "Производители"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Material(models.Model):

    id = models.AutoField(primary_key=True)
    name = models.CharField("Название", max_length=80, unique=True)
    description = models.TextField("Описание", blank=True)

    class Meta:
        verbose_name = "Материал"
        verbose_name_plural = "Материалы"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Shop(models.Model):

    id = models.AutoField(primary_key=True)
    name = models.CharField("Название", max_length=150)
    address = models.CharField("Адрес", max_length=255)
    phone = models.CharField("Телефон", max_length=30, blank=True)
    photo = models.ImageField(
        "Фото магазина", upload_to="shops/", blank=True, null=True
    )
    working_hours = models.CharField(
        "Часы работы",
        max_length=100,
        blank=True,
        help_text="Например: пн-вс 10:00-22:00",
    )

    class Meta:
        verbose_name = "Магазин"
        verbose_name_plural = "Магазины"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Product(models.Model):



    id = models.AutoField(primary_key=True)

    name = models.CharField(
        "Название",
        max_length=200,
    )

    description = models.TextField(
        "Описание",
        blank=True,
    )

    price = models.DecimalField(
        "Цена",
        max_digits=10,
        decimal_places=2,
    )

    image = models.ImageField(
        "Изображение",
        upload_to="products/",
        blank=True,
        null=True,
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="products",
        verbose_name="Категория",
    )
    brand = models.ForeignKey(
        Brand,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="products",
        verbose_name="Бренд",
    )
    manufacturer = models.ForeignKey(
        Manufacturer,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="products",
        verbose_name="Производитель",
    )
    materials = models.ManyToManyField(
        Material,
        blank=True,
        related_name="products",
        verbose_name="Материалы",
    )

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"
        ordering = ["-id"]

    def __str__(self):
        return self.name


class Review(models.Model):



    id = models.AutoField(primary_key=True)
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="reviews",
        verbose_name="Товар",
    )
    author_name = models.CharField("Автор", max_length=100)
    rating = models.PositiveSmallIntegerField(
        "Рейтинг",
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )
    text = models.TextField("Текст отзыва")
    created_at = models.DateTimeField("Создан", auto_now_add=True)

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.author_name} → {self.product.name}"


class PromoCampaign(models.Model):

    id = models.AutoField(primary_key=True)
    title = models.CharField("Заголовок акции", max_length=200)
    description = models.TextField("Описание", blank=True)
    banner = models.ImageField(
        "Баннер", upload_to="promos/", blank=True, null=True
    )
    start_date = models.DateField("Дата начала")
    end_date = models.DateField("Дата окончания")
    discount_percent = models.PositiveSmallIntegerField(
        "Скидка %",
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        default=0,
    )
    products = models.ManyToManyField(
        Product,
        blank=True,
        related_name="promos",
        verbose_name="Товары в акции",
    )

    class Meta:
        verbose_name = "Акция"
        verbose_name_plural = "Акции"
        ordering = ["-start_date"]

    def __str__(self):
        return self.title
