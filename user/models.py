from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from decimal import Decimal
from simple_history.models import HistoricalRecords


class User(AbstractUser):
    email = models.EmailField(unique=True, verbose_name='Email')

    username = models.CharField(max_length=150, unique=False, blank=True, null=True, verbose_name='username')

    first_name = models.CharField(max_length=150, verbose_name='имя')
    last_name = models.CharField(max_length=150, verbose_name='фамилия')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

    groups = models.ManyToManyField(
        Group,
        verbose_name='groups',
        blank=True,
        help_text='The groups this user belongs to.',
        related_name='custom_user_set',
        related_query_name='user',
    )

    history = HistoricalRecords()

    user_permissions = models.ManyToManyField(
        Permission,
        verbose_name='user permissions',
        blank=True,
        help_text='Specific permissions for this user.',
        related_name='custom_user_set',
        related_query_name='user',
    )

    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name='Телефон')
    birth_date = models.DateField(blank=True, null=True, verbose_name='Дата рождения')
    avatar = models.ImageField(
        upload_to='avatars/', blank=True, verbose_name='Аватар'
    )

    class Role(models.TextChoices):
        CLIENT = 'client', 'Клиент'
        MANAGER = 'manager', 'Менеджер'
        ADMIN = 'admin', 'Админ'

    role = models.CharField(
        max_length=20, choices=Role.choices, default=Role.CLIENT, verbose_name='Роль'
    )

    def __str__(self):
        return f'{self.email} ({self.get_full_name()})'

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

class Favorite(models.Model):
    user = models.OneToOneField('User', on_delete=models.CASCADE, related_name='favorite', verbose_name='Пользователь')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')

    class Meta:
        verbose_name = 'Избранное'
        verbose_name_plural = 'Избранное'

    def __str__(self):
        return f'{self.user.email} - избранное'


class FavoriteItem(models.Model):
    favorite = models.ForeignKey(Favorite, on_delete=models.CASCADE, related_name='items', verbose_name='Избранное')
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE, verbose_name='Тип контента')
    object_id = models.PositiveIntegerField(verbose_name='ID объекта')
    item = GenericForeignKey('content_type', 'object_id')
    added_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления')

    class Meta:
        ordering = ['-added_at']
        indexes = [
            models.Index(fields=['object_id']),
        ]
        verbose_name = 'Товар в избранном'
        verbose_name_plural = 'Товары в избранном'
        unique_together = ['favorite', 'content_type', 'object_id']

    def __str__(self):
        return f'{self.item}'


class Basket(models.Model):
    user = models.OneToOneField('User', on_delete=models.CASCADE, related_name='basket', verbose_name='Пользователь')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')

    class Meta:
        verbose_name = 'Корзина'
        verbose_name_plural = 'Корзины'

    def __str__(self):
        return f'{self.user.email} - корзина'

    def get_total_price(self):
        total =  sum(item.get_total_price() for item in self.items.all())
        return max(Decimal('0'), total)


class BasketItem(models.Model):
    basket = models.ForeignKey(Basket, on_delete=models.CASCADE, related_name='items', verbose_name='Корзина')
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE, verbose_name='Тип контента')
    object_id = models.PositiveIntegerField(verbose_name='ID объекта')
    item = GenericForeignKey('content_type', 'object_id')
    quantity = models.PositiveIntegerField(default=1, verbose_name='Количество')
    added_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления')

    class Meta:
        ordering = ['added_at']
        indexes = [
            models.Index(fields=['object_id']),
        ]
        verbose_name = 'Товар в корзине'
        verbose_name_plural = 'Товары в корзине'
        unique_together = ['basket', 'content_type', 'object_id']

    def __str__(self):
        return f'{self.item} x {self.quantity}'

    def get_total_price(self):
        if hasattr(self.item, 'price'):
            return self.item.price * self.quantity
        return 0


class Order(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Черновик'),
        ('confirmed', 'Подтвержден'),
        ('shipped', 'Отправлен'),
        ('delivered', 'Доставлен'),
        ('cancelled', 'Отменен'),
    ]

    Method_Choices = [
        ('Курьер', 'Курьер'),
        ('Почта России', 'Почта России'),
        ('СДЭК', 'СДЭК'),
        ('Самовывоз', 'Самовывоз'),
    ]

    payment_method_choices = [
        ('карта','Карта'),
        ('наличные', 'Наличные'),
        ('онлайн', 'Онлайн'),
        ('при получении', 'При получении'),
    ]

    user = models.ForeignKey('User', on_delete=models.CASCADE, related_name='orders', verbose_name='Пользователь')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft', verbose_name='Статус')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Общая стоимость')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')

    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE, verbose_name='Тип контента')
    object_id = models.PositiveIntegerField(verbose_name='ID объекта')
    item = GenericForeignKey('content_type', 'object_id')
    

    shipping_address = models.TextField(verbose_name='Адрес доставки')
    shipping_method = models.CharField(max_length=100,choices=Method_Choices, verbose_name='Способ доставки')
    payment_method = models.CharField(max_length=100, choices=payment_method_choices, verbose_name='Способ оплаты')

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'

    def __str__(self):
        return f'Заказ {self.id} - {self.user.email}'

    def get_total_price(self):
        return self.total_price
