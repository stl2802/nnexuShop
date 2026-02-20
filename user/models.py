from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from decimal import Decimal
from simple_history.models import HistoricalRecords


class User(AbstractUser):
    email = models.EmailField(unique=True, verbose_name='Email')

    username = models.CharField(max_length=150, unique=False, blank=True, null=True, verbose_name='username')

    favorite = models.OneToOneField('Favorite', on_delete=models.CASCADE, verbose_name='любимое', related_name='user')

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
    def ce(self):
        return f"{self.first_name} {self.last_name}"

class Favorite(models.Model):
    user = models.OneToOneField('User', on_delete=models.CASCADE, related_name='favorite')
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    item = GenericForeignKey('content_type', 'object_id')
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['added_at']
        indexes = [
            models.Index(fields=['object_id']),
        ]
        verbose_name = 'Избранное'
        verbose_name_plural = 'Избранное'
        unique_together = ['user', 'content_type', 'object_id']

    def __str__(self):
        return f'{self.user.email} - избранное'


class Basket(models.Model):
    user = models.OneToOneField('User', on_delete=models.CASCADE, related_name='basket')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Корзина'
        verbose_name_plural = 'Корзины'

    def __str__(self):
        return f'{self.user.email} - корзина'

    def get_total_price(self):
        total =  sum(item.get_total_price() for item in self.items.all())
        return max(Decimal('0'), total)


class BasketItem(models.Model):
    basket = models.ForeignKey(Basket, on_delete=models.CASCADE, related_name='items')
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    item = GenericForeignKey('content_type', 'object_id')
    quantity = models.PositiveIntegerField(default=1 , verbose_name="количество")
    added_at = models.DateTimeField(auto_now_add=True)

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
