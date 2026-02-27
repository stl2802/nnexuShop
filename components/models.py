from django.db import models


class Motherboard(models.Model):
    name = models.CharField(max_length=255, unique=True, blank=True, verbose_name='Артикул')
    title = models.CharField(max_length=255, blank=True, null=True, verbose_name='Название')
    price = models.DecimalField(decimal_places=2, max_digits=10, verbose_name='Цена')
    count_on_hand = models.IntegerField(null=True, verbose_name='Количество на складе')
    possibility_order = models.BooleanField(default=True, verbose_name='Возможность заказа')
    manufacturer = models.CharField(max_length=100, verbose_name='Производитель')
    socket = models.CharField(max_length=50, verbose_name='Сокет')
    chipset = models.CharField(max_length=50, verbose_name='Чипсет')
    form_factor = models.CharField(max_length=50, verbose_name='Форм-фактор')
    ram_type = models.CharField(max_length=20, verbose_name='Тип памяти')
    ram_slots = models.IntegerField(verbose_name='Слотов памяти')
    max_ram = models.IntegerField(verbose_name='Максимум памяти (GB)')
    m2_slots = models.IntegerField(default=0, verbose_name='M.2 слотов')
    pcie_slots = models.IntegerField(default=0, verbose_name='PCIe слотов')

    class Meta:
        ordering = ['price']
        indexes = [
            models.Index(fields=['socket']),
            models.Index(fields=['name']),
        ]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(price__gt=0),
                name='motherboard_price_positive',
            ),
        ]
        verbose_name = 'Материнская плата'
        verbose_name_plural = 'Материнские платы'

    def __str__(self):
        return self.title


class Processor(models.Model):
    name = models.CharField(max_length=255, unique=True, blank=True, verbose_name='Артикул')
    title = models.CharField(max_length=255, blank=True, null=True, verbose_name='Название')
    price = models.DecimalField(decimal_places=2, max_digits=10, verbose_name='Цена')
    count_on_hand = models.IntegerField(default=0, verbose_name='Количество на складе')
    possibility_order = models.BooleanField(default=True, verbose_name='Возможность заказа')
    manufacturer = models.CharField(max_length=100, verbose_name='Производитель')
    socket = models.CharField(max_length=50, verbose_name='Сокет')
    cores = models.IntegerField(verbose_name='Ядер')
    threads = models.IntegerField(verbose_name='Потоков')
    base_frequency = models.DecimalField(max_digits=4, decimal_places=2, verbose_name='Базовая частота (GHz)')
    turbo_frequency = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True, verbose_name='Турбо частота (GHz)')
    tdp = models.IntegerField(verbose_name='TDP (Watts)')
    integrated_graphics = models.BooleanField(default=False, verbose_name='Встроенная графика')

    class Meta:
        ordering = ['price']
        indexes = [
            models.Index(fields=['cores']),
            models.Index(fields=['name']),
        ]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(price__gt=0),
                name='processor_price_positive',
            ),
        ]
        verbose_name = 'Процессор'
        verbose_name_plural = 'Процессоры'

    def __str__(self):
        return self.title


class VideoCard(models.Model):
    name = models.CharField(max_length=255, unique=True, blank=True, verbose_name='Артикул')
    title = models.CharField(max_length=255, blank=True, null=True, verbose_name='Название')
    price = models.DecimalField(decimal_places=2, max_digits=10, verbose_name='Цена')
    count_on_hand = models.IntegerField(default=0, verbose_name='Количество на складе')
    possibility_order = models.BooleanField(default=True, verbose_name='Возможность заказа')
    manufacturer = models.CharField(max_length=100, verbose_name='Производитель')
    gpu_model = models.CharField(max_length=100, verbose_name='Модель GPU')
    vram = models.IntegerField(verbose_name='Видеопамять (GB)')
    vram_type = models.CharField(max_length=20, verbose_name='Тип видеопамяти')
    power_consumption = models.IntegerField(verbose_name='Потребление (Watts)')
    recommended_psu = models.IntegerField(verbose_name='Рекомендуемый БП (Watts)')
    length = models.IntegerField(verbose_name='Длина (mm)')
    slots = models.DecimalField(max_digits=3, decimal_places=1, verbose_name='Слотов')

    class Meta:
        ordering = ['price']
        indexes = [
            models.Index(fields=['gpu_model']),
            models.Index(fields=['vram']),
        ]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(price__gt=0),
                name='videocard_price_positive',
            ),
        ]
        verbose_name = 'Видеокарта'
        verbose_name_plural = 'Видеокарты'

    def __str__(self):
        return self.title


class RAM(models.Model):
    name = models.CharField(max_length=255, unique=True, blank=True, verbose_name='Артикул')
    title = models.CharField(max_length=255, blank=True, null=True, verbose_name='Название')
    price = models.DecimalField(decimal_places=2, max_digits=10, verbose_name='Цена')
    count_on_hand = models.IntegerField(default=0, verbose_name='Количество на складе')
    possibility_order = models.BooleanField(default=True, verbose_name='Возможность заказа')
    manufacturer = models.CharField(max_length=100, verbose_name='Производитель')
    ram_type = models.CharField(max_length=20, verbose_name='Тип памяти')
    capacity = models.IntegerField(verbose_name='Объем (GB)')
    frequency = models.IntegerField(verbose_name='Частота (MHz)')
    modules = models.IntegerField(verbose_name='Модулей в комплекте')
    cas_latency = models.CharField(max_length=20, verbose_name='CAS латентность')

    class Meta:
        ordering = ['price']
        indexes = [
            models.Index(fields=['ram_type']),
            models.Index(fields=['modules']),
        ]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(price__gt=0),
                name='ram_price_positive',
            ),
        ]
        verbose_name = 'Оперативная память'
        verbose_name_plural = 'Оперативная память'

    def __str__(self):
        return self.title


class Storage(models.Model):
    STORAGE_TYPES = [
        ('SSD_M2', 'SSD M.2 NVMe'),
        ('SSD_SATA', 'SSD SATA'),
        ('HDD', 'HDD'),
    ]
    
    name = models.CharField(max_length=255, unique=True, blank=True, verbose_name='Артикул')
    title = models.CharField(max_length=255, blank=True, null=True, verbose_name='Название')
    price = models.DecimalField(decimal_places=2, max_digits=10, verbose_name='Цена')
    count_on_hand = models.IntegerField(default=0, verbose_name='Количество на складе')
    possibility_order = models.BooleanField(default=True, verbose_name='Возможность заказа')
    manufacturer = models.CharField(max_length=100, verbose_name='Производитель')
    storage_type = models.CharField(max_length=20, choices=STORAGE_TYPES, verbose_name='Тип накопителя')
    capacity = models.IntegerField(verbose_name='Объем (GB)')
    read_speed = models.IntegerField(null=True, blank=True, verbose_name='Скорость чтения (MB/s)')
    write_speed = models.IntegerField(null=True, blank=True, verbose_name='Скорость записи (MB/s)')

    class Meta:
        ordering = ['price']
        constraints = [
            models.CheckConstraint(
                condition=models.Q(price__gt=0),
                name='storage_price_positive',
            ),
        ]
        verbose_name = 'Накопитель'
        verbose_name_plural = 'Накопители'

    def __str__(self):
        return self.title


class Cooler(models.Model):
    COOLER_TYPES = [
        ('AIR', 'Воздушное'),
        ('LIQUID', 'Жидкостное'),
    ]
    
    name = models.CharField(max_length=255, unique=True, blank=True, verbose_name='Артикул')
    title = models.CharField(max_length=255, blank=True, null=True, verbose_name='Название')
    price = models.DecimalField(decimal_places=2, max_digits=10, verbose_name='Цена')
    count_on_hand = models.IntegerField(default=0, verbose_name='Количество на складе')
    possibility_order = models.BooleanField(default=True, verbose_name='Возможность заказа')
    manufacturer = models.CharField(max_length=100, verbose_name='Производитель')
    cooler_type = models.CharField(max_length=20, choices=COOLER_TYPES, verbose_name='Тип кулера')
    compatible_sockets = models.CharField(max_length=255, verbose_name='Совместимые сокеты')
    tdp_rating = models.IntegerField(verbose_name='TDP (Watts)')
    height = models.IntegerField(null=True, blank=True, verbose_name='Высота (mm)')
    radiator_size = models.IntegerField(null=True, blank=True, verbose_name='Размер радиатора (mm)')

    class Meta:
        ordering = ['price']
        constraints = [
            models.CheckConstraint(
                condition=models.Q(price__gt=0),
                name='cooler_price_positive',
            ),
        ]
        verbose_name = 'Кулер'
        verbose_name_plural = 'Кулеры'

    def __str__(self):
        return self.title


class PowerSupply(models.Model):
    name = models.CharField(max_length=255, unique=True, blank=True, verbose_name='Артикул')
    title = models.CharField(max_length=255, blank=True, null=True, verbose_name='Название')
    price = models.DecimalField(decimal_places=2, max_digits=10, verbose_name='Цена')
    count_on_hand = models.IntegerField(default=0, verbose_name='Количество на складе')
    possibility_order = models.BooleanField(default=True, verbose_name='Возможность заказа')
    manufacturer = models.CharField(max_length=100, verbose_name='Производитель')
    wattage = models.IntegerField(verbose_name='Мощность (Watts)')
    efficiency = models.CharField(max_length=50, verbose_name='Эффективность')
    modular = models.BooleanField(default=False, verbose_name='Модульный')
    form_factor = models.CharField(max_length=50, default='ATX', verbose_name='Форм-фактор')

    class Meta:
        ordering = ['price']
        constraints = [
            models.CheckConstraint(
                condition=models.Q(price__gt=0),
                name='powersupply_price_positive',
            ),
        ]
        verbose_name = 'Блок питания'
        verbose_name_plural = 'Блоки питания'

    def __str__(self):
        return self.title


class Case(models.Model):
    name = models.CharField(max_length=255, unique=True, blank=True, verbose_name='Артикул')
    title = models.CharField(max_length=255, blank=True, null=True, verbose_name='Название')
    price = models.DecimalField(decimal_places=2, max_digits=10, verbose_name='Цена')
    count_on_hand = models.IntegerField(default=0, verbose_name='Количество на складе')
    possibility_order = models.BooleanField(default=True, verbose_name='Возможность заказа')
    manufacturer = models.CharField(max_length=100, verbose_name='Производитель')
    
    form_factor = models.CharField(max_length=50, verbose_name='Форм-фактор')
    max_gpu_length = models.IntegerField(verbose_name='Макс. длина GPU (mm)')
    max_cooler_height = models.IntegerField(verbose_name='Макс. высота кулера (mm)')
    psu_included = models.BooleanField(default=False, verbose_name='БП в комплекте')

    class Meta:
        ordering = ['price']
        constraints = [
            models.CheckConstraint(
                condition=models.Q(price__gt=0),
                name='case_price_positive',
            ),
        ]
        verbose_name = 'Корпус'
        verbose_name_plural = 'Корпуса'

    def __str__(self):
        return self.title
