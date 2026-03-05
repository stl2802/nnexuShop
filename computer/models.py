from django.db import models
from django.urls import reverse
from components.models import (
    Motherboard, Processor, VideoCard, RAM, Storage, 
    Cooler, PowerSupply, Case
)


class Computer(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название')
    description = models.TextField(blank=True, null=True, verbose_name='Описание')
    price = models.DecimalField(max_digits=10, decimal_places=2, editable=False, verbose_name='Цена')
    
    STATUS_CHOICES = [
        ('available', 'Доступен'),
        ('assembling', 'Собирается'),
        ('delivery', 'Доставляется'),
        ('delivered', 'Доставлен'),
        ('received', 'Получен'),
    ]
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='available', verbose_name='Статус')
    is_available = models.BooleanField(default=True, verbose_name='В наличии')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')

    class Meta:
        ordering = ['price']
        constraints = [
            models.CheckConstraint(condition=models.Q(price__gt=0), name='price_positive'),
        ]
        verbose_name = 'Компьютер'
        verbose_name_plural = 'Компьютеры'

    def calculate_price(self):
        total = 0
        for field in self._meta.get_fields():
            if field.is_relation and not field.many_to_many:
                component = getattr(self, field.name, None)
                if component and hasattr(component, 'price'):
                    total += component.price
        return total

    def save(self, *args, **kwargs):
        self.price = self.calculate_price()
        super().save(*args, **kwargs)

    def get_device_type(self):
        if hasattr(self, 'screen_size'):
            return 'Ноутбук'
        elif hasattr(self, 'rack_units'):
            return 'Сервер'
        elif hasattr(self, 'ecc_memory'):
            return 'Рабочая станция'
        else:
            return 'Настольный ПК'


    @property
    def class_name(self):
        return self.__class__.__name__

    def get_absolute_url(self):
        return reverse('detail', kwargs={'computer_id': self.pk})

    def __str__(self):
        return self.name



class PC(Computer):
    motherboard = models.ForeignKey(Motherboard, on_delete=models.PROTECT, verbose_name='Материнская плата')
    processor = models.ForeignKey(Processor, on_delete=models.PROTECT, verbose_name='Процессор')
    video_card = models.ForeignKey(VideoCard, on_delete=models.PROTECT, null=True, blank=True, verbose_name='Видеокарта')
    ram = models.ForeignKey(RAM, on_delete=models.PROTECT, verbose_name='Оперативная память')
    storage = models.ForeignKey(Storage, on_delete=models.PROTECT, verbose_name='Накопитель')
    cooler = models.ForeignKey(Cooler, on_delete=models.PROTECT, null=True, blank=True, verbose_name='Кулер')
    power_supply = models.ForeignKey(PowerSupply, on_delete=models.PROTECT, verbose_name='Блок питания')
    case = models.ForeignKey(Case, on_delete=models.PROTECT, null=True, blank=True, verbose_name='Корпус')

    class Meta:
        verbose_name = 'Настольный ПК'
        verbose_name_plural = 'Настольные ПК'

    def __str__(self):
        return self.name


class Notebook(Computer):
    processor = models.ForeignKey(Processor, on_delete=models.PROTECT, verbose_name='Процессор')
    video_card = models.ForeignKey(VideoCard, on_delete=models.PROTECT, null=True, blank=True, verbose_name='Видеокарта')
    ram = models.ForeignKey(RAM, on_delete=models.PROTECT, verbose_name='Оперативная память')
    storage = models.ForeignKey(Storage, on_delete=models.PROTECT, verbose_name='Накопитель')
    
    screen_size = models.DecimalField(max_digits=4, decimal_places=2, verbose_name='Диагональ экрана (дюймы)')
    screen_resolution = models.CharField(max_length=50, verbose_name='Разрешение экрана')
    battery_capacity = models.IntegerField(verbose_name='Емкость батареи (Wh)')
    weight = models.DecimalField(max_digits=4, decimal_places=2, verbose_name='Вес (кг)')

    
    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(weight__gt=0),
                name='weight_positive',
            ),
        ]
        verbose_name = 'Ноутбук'
        verbose_name_plural = 'Ноутбуки'

    def __str__(self):
        return self.name


class WorkStation(Computer):
    motherboard = models.ForeignKey(Motherboard, on_delete=models.PROTECT, verbose_name='Материнская плата')
    processor = models.ForeignKey(Processor, on_delete=models.PROTECT, verbose_name='Процессор')
    video_card = models.ForeignKey(VideoCard, on_delete=models.PROTECT, verbose_name='Видеокарта')
    ram = models.ForeignKey(RAM, on_delete=models.PROTECT, verbose_name='Оперативная память')
    storage = models.ForeignKey(Storage, on_delete=models.PROTECT, verbose_name='Накопитель')
    cooler = models.ForeignKey(Cooler, on_delete=models.PROTECT, verbose_name='Кулер')
    power_supply = models.ForeignKey(PowerSupply, on_delete=models.PROTECT, verbose_name='Блок питания')
    case = models.ForeignKey(Case, on_delete=models.PROTECT, verbose_name='Корпус')
    
    ecc_memory = models.BooleanField(default=True, verbose_name='ECC память')
    raid_support = models.BooleanField(default=True, verbose_name='Поддержка RAID')

    class Meta:
        verbose_name = 'Рабочая станция'
        verbose_name_plural = 'Рабочие станции'

    def __str__(self):
        return self.name


class Server(Computer):
    motherboard = models.ForeignKey(Motherboard, on_delete=models.PROTECT, verbose_name='Материнская плата')
    processor = models.ForeignKey(Processor, on_delete=models.PROTECT, verbose_name='Процессор')
    ram = models.ForeignKey(RAM, on_delete=models.PROTECT, verbose_name='Оперативная память')
    storage = models.ForeignKey(Storage, on_delete=models.PROTECT, verbose_name='Накопитель')
    video_card = models.ForeignKey(VideoCard, on_delete=models.CASCADE, blank=True, null=True, verbose_name='Видеокарта')
    power_supply = models.ForeignKey(PowerSupply, on_delete=models.PROTECT, verbose_name='Блок питания')
    case = models.ForeignKey(Case, on_delete=models.PROTECT, verbose_name='Корпус')
    
    rack_units = models.IntegerField(default=1, verbose_name='Rack Units (U)')
    redundant_psu = models.BooleanField(default=True, verbose_name='Резервный БП')
    hot_swap_support = models.BooleanField(default=True, verbose_name='Поддержка Hot-Swap')

    class Meta:
        verbose_name = 'Сервер'
        verbose_name_plural = 'Серверы'

    def __str__(self):
        return self.name
    