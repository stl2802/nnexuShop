from django.db import models
from components.models import (
    Motherboard, Processor, VideoCard, RAM, Storage, 
    Cooler, PowerSupply, Case
)


class Computer(models.Model):
    name = models.CharField(max_length=100, null=True, blank=True)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, editable=False)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['price']
        constraints = [
            models.CheckConstraint(
                condition=models.Q(price__gt=0),
                name='price_positive',
            ),
        ]
        abstract = True

    def calculate_price(self):
        """Автоматический расчет цены на основе компонентов"""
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


class PC(Computer):
    motherboard = models.ForeignKey(Motherboard, on_delete=models.PROTECT)
    processor = models.ForeignKey(Processor, on_delete=models.PROTECT)
    video_card = models.ForeignKey(VideoCard, on_delete=models.PROTECT, null=True, blank=True)
    ram = models.ForeignKey(RAM, on_delete=models.PROTECT)
    storage = models.ForeignKey(Storage, on_delete=models.PROTECT)
    cooler = models.ForeignKey(Cooler, on_delete=models.PROTECT, null=True, blank=True)
    power_supply = models.ForeignKey(PowerSupply, on_delete=models.PROTECT)
    case = models.ForeignKey(Case, on_delete=models.PROTECT, null=True, blank=True)

    class Meta:
        verbose_name = 'Настольный ПК'
        verbose_name_plural = 'Настольные ПК'

    def __str__(self):
        return self.name


class Notebook(Computer):
    processor = models.ForeignKey(Processor, on_delete=models.PROTECT)
    video_card = models.ForeignKey(VideoCard, on_delete=models.PROTECT, null=True, blank=True)
    ram = models.ForeignKey(RAM, on_delete=models.PROTECT)
    storage = models.ForeignKey(Storage, on_delete=models.PROTECT)
    
    screen_size = models.DecimalField(max_digits=4, decimal_places=2)
    screen_resolution = models.CharField(max_length=50) 
    battery_capacity = models.IntegerField()
    weight = models.DecimalField(max_digits=4, decimal_places=2)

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
    motherboard = models.ForeignKey(Motherboard, on_delete=models.PROTECT)
    processor = models.ForeignKey(Processor, on_delete=models.PROTECT)
    video_card = models.ForeignKey(VideoCard, on_delete=models.PROTECT)
    ram = models.ForeignKey(RAM, on_delete=models.PROTECT)
    storage = models.ForeignKey(Storage, on_delete=models.PROTECT)
    cooler = models.ForeignKey(Cooler, on_delete=models.PROTECT)
    power_supply = models.ForeignKey(PowerSupply, on_delete=models.PROTECT)
    case = models.ForeignKey(Case, on_delete=models.PROTECT)
    
    ecc_memory = models.BooleanField(default=True)
    raid_support = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Рабочая станция'
        verbose_name_plural = 'Рабочие станции'

    def __str__(self):
        return self.name


class Server(Computer):
    motherboard = models.ForeignKey(Motherboard, on_delete=models.PROTECT)
    processor = models.ForeignKey(Processor, on_delete=models.PROTECT, blank=True, null=True)
    ram = models.ForeignKey(RAM, on_delete=models.PROTECT)
    storage = models.ForeignKey(Storage, on_delete=models.PROTECT)
    video_card = models.ForeignKey(VideoCard, on_delete=models.CASCADE, blank=True, null=True)
    power_supply = models.ForeignKey(PowerSupply, on_delete=models.PROTECT)
    case = models.ForeignKey(Case, on_delete=models.PROTECT)
    
    rack_units = models.IntegerField(default=1)
    redundant_psu = models.BooleanField(default=True)
    hot_swap_support = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Сервер'
        verbose_name_plural = 'Серверы'

    def __str__(self):
        return self.name
    