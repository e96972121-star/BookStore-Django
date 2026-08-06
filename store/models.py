from django.db import models


class Category(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name="Название категории"
    )

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(
        max_length=200,
        verbose_name="Название"
    )

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        verbose_name="Цена"
    )

    description = models.TextField(
        verbose_name="Описание"
    )

    image = models.ImageField(
        upload_to="products/",
        blank=True,
        null=True,
        verbose_name="Обложка"
    )

    quantity = models.PositiveIntegerField(
        default=0,
        verbose_name="Количество"
    )

    def __str__(self):
        return self.name


class Cart(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        verbose_name="Товар"
    )

    quantity = models.PositiveIntegerField(
        default=1,
        verbose_name="Количество"
    )

    created = models.DateTimeField(
        auto_now_add=True
    )

    def total_price(self):
        return self.product.price * self.quantity

    def __str__(self):
        return self.product.name


class Order(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        verbose_name="Товар"
    )

    quantity = models.PositiveIntegerField(
        default=1,
        verbose_name="Количество"
    )

    created = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Заказ: {self.product.name}"

class Order(models.Model):

    name = models.CharField(
        max_length=100,
        verbose_name="ФИО"
    )

    phone = models.CharField(
        max_length=20,
        verbose_name="Телефон"
    )

    email = models.EmailField(
        verbose_name="Email"
    )

    address = models.TextField(
        verbose_name="Адрес доставки"
    )

    created = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Заказ №{self.id} - {self.name}"