from django.db import models


class Category(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name='Название категории'
    )
    description = models.TextField(
        blank=True,
        verbose_name='Описание'
    )

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(
        max_length=150,
        verbose_name='Название продукта'
    )
    description = models.TextField(
        blank=True,
        verbose_name='Описание'
    )
    image = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True,
        verbose_name='Изображение'
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='products',
        verbose_name='Категория'
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Цена'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата последнего изменения'
    )

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'

    def __str__(self):
        return (f"Название родукта: {self.name}\n"
                f"Описание: {self.description}\n"
                f"Категория: {self.category}\n"
                f"Цена: {self.price}\n"
                f"Дата создания: {self.created_at}\n"
                f"Дата последнего изменения: {self.updated_at}\n"
        )


class Contact(models.Model):
    country = models.CharField(
        max_length=100,
        verbose_name='Страна'
    )
    inn = models.CharField(
        max_length=20,
        verbose_name='ИНН'
    )
    address = models.CharField(
        max_length=255,
        verbose_name='Адрес'
    )
    phone = models.CharField(
        max_length=30,
        blank=True,
        verbose_name='Телефон'
    )
    email = models.EmailField(
        blank=True,
        verbose_name='Электронная почта'
    )

    class Meta:
        verbose_name = 'Контакт'
        verbose_name_plural = 'Контактные данные'

    def __str__(self):
        return f'{self.country}, {self.address}'



