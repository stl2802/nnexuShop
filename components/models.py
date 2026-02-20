from django.db import models


class Motherboard(models.Model):
    name = models.CharField(max_length=255, unique=True, blank=True)
    title = models.CharField(max_length=255,blank=True,null=True)
    price = models.DecimalField(decimal_places=2, max_digits=10)
    count_on_hand = models.IntegerField(null=True)
    possibility_order = models.BooleanField(default=True)
    manufacturer = models.CharField(max_length=100)
    socket = models.CharField(max_length=50)
    chipset = models.CharField(max_length=50)
    form_factor = models.CharField(max_length=50) 
    ram_type = models.CharField(max_length=20)
    ram_slots = models.IntegerField()
    max_ram = models.IntegerField()
    m2_slots = models.IntegerField(default=0)
    pcie_slots = models.IntegerField(default=0)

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
    name = models.CharField(max_length=255, unique=True, blank=True)
    title = models.CharField(max_length=255,blank=True,null=True)
    price = models.DecimalField(decimal_places=2, max_digits=10)
    count_on_hand = models.IntegerField(default=0)
    possibility_order = models.BooleanField(default=True)
    manufacturer = models.CharField(max_length=100)
    socket = models.CharField(max_length=50)
    cores = models.IntegerField()
    threads = models.IntegerField()
    base_frequency = models.DecimalField(max_digits=4, decimal_places=2)
    turbo_frequency = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    tdp = models.IntegerField()
    integrated_graphics = models.BooleanField(default=False)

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
    name = models.CharField(max_length=255, unique=True, blank=True)
    title = models.CharField(max_length=255,blank=True,null=True)
    price = models.DecimalField(decimal_places=2, max_digits=10)
    count_on_hand = models.IntegerField(default=0)
    possibility_order = models.BooleanField(default=True)
    manufacturer = models.CharField(max_length=100)
    gpu_model = models.CharField(max_length=100)
    vram = models.IntegerField()
    vram_type = models.CharField(max_length=20)
    power_consumption = models.IntegerField()
    recommended_psu = models.IntegerField()
    length = models.IntegerField()
    slots = models.DecimalField(max_digits=3, decimal_places=1)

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
    name = models.CharField(max_length=255, unique=True, blank=True)
    title = models.CharField(max_length=255,blank=True,null=True)
    price = models.DecimalField(decimal_places=2, max_digits=10)
    count_on_hand = models.IntegerField(default=0)
    possibility_order = models.BooleanField(default=True)
    manufacturer = models.CharField(max_length=100)
    ram_type = models.CharField(max_length=20)
    capacity = models.IntegerField()
    frequency = models.IntegerField()
    modules = models.IntegerField()
    cas_latency = models.CharField(max_length=20)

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
    
    name = models.CharField(max_length=255, unique=True, blank=True)
    title = models.CharField(max_length=255,blank=True,null=True)
    price = models.DecimalField(decimal_places=2, max_digits=10)
    count_on_hand = models.IntegerField(default=0)
    possibility_order = models.BooleanField(default=True)
    manufacturer = models.CharField(max_length=100)
    storage_type = models.CharField(max_length=20, choices=STORAGE_TYPES)
    capacity = models.IntegerField()
    read_speed = models.IntegerField(null=True, blank=True)
    write_speed = models.IntegerField(null=True, blank=True)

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
    
    name = models.CharField(max_length=255, unique=True, blank=True)
    title = models.CharField(max_length=255,blank=True,null=True)
    price = models.DecimalField(decimal_places=2, max_digits=10)
    count_on_hand = models.IntegerField(default=0)
    possibility_order = models.BooleanField(default=True)
    manufacturer = models.CharField(max_length=100)
    cooler_type = models.CharField(max_length=20, choices=COOLER_TYPES)
    compatible_sockets = models.CharField(max_length=255)
    tdp_rating = models.IntegerField()
    height = models.IntegerField(null=True, blank=True)
    radiator_size = models.IntegerField(null=True, blank=True)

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
    name = models.CharField(max_length=255, unique=True, blank=True)
    title = models.CharField(max_length=255,blank=True,null=True)
    price = models.DecimalField(decimal_places=2, max_digits=10)
    count_on_hand = models.IntegerField(default=0)
    possibility_order = models.BooleanField(default=True)
    manufacturer = models.CharField(max_length=100)
    wattage = models.IntegerField()
    efficiency = models.CharField(max_length=50)
    modular = models.BooleanField(default=False)
    form_factor = models.CharField(max_length=50, default='ATX')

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
    name = models.CharField(max_length=255, unique=True, blank=True)
    title = models.CharField(max_length=255,blank=True,null=True)
    price = models.DecimalField(decimal_places=2, max_digits=10)
    count_on_hand = models.IntegerField(default=0)
    possibility_order = models.BooleanField(default=True)
    manufacturer = models.CharField(max_length=100)
    
    form_factor = models.CharField(max_length=50)
    max_gpu_length = models.IntegerField()
    max_cooler_height = models.IntegerField()
    psu_included = models.BooleanField(default=False)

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
