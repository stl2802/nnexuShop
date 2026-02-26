from django.core.management.base import BaseCommand
from faker import Faker
from components.models import Motherboard, Processor, VideoCard, RAM, Storage, Cooler, PowerSupply, Case
from random import randint, choice


class Command(BaseCommand):
    help = 'Заполняет БД фейковыми компонентами'

    def add_arguments(self, parser):
        parser.add_argument('--count', type=int, default=10, help='Количество каждого типа компонентов')

    def handle(self, *args, **options):
        fake = Faker('ru_RU')
        count = options['count']
        created = {}
        
        for _ in range(count):
            Motherboard.objects.create(
                name=fake.unique.bothify('MB-####'),
                title=f"{choice(['ASUS', 'MSI', 'Gigabyte'])} {fake.word().upper()} {choice(['PRO', 'GAMING', 'PLUS'])}",
                price=randint(5000, 30000),
                manufacturer=choice(['ASUS', 'MSI', 'Gigabyte', 'ASRock']),
                socket=choice(['LGA1700', 'AM5', 'AM4']),
                chipset=choice(['Z790', 'B760', 'X670', 'B650']),
                form_factor=choice(['ATX', 'mATX', 'ITX']),
                ram_type=choice(['DDR4', 'DDR5']),
                ram_slots=choice([2, 4]),
                max_ram=choice([64, 128, 192]),
                m2_slots=choice([2, 3, 4]),
                pcie_slots=choice([2, 3, 4]),
                count_on_hand=randint(0, 50),
                possibility_order=True,
            )
        created['Материнские платы'] = count
        
        for _ in range(count):
            Processor.objects.create(
                name=fake.unique.bothify('CPU-####'),
                title=f"{choice(['Intel Core', 'AMD Ryzen'])} {choice(['i9', 'i7', 'i5', '9', '7', '5'])}-{randint(10000, 14900)}",
                price=randint(10000, 60000),
                manufacturer=choice(['Intel', 'AMD']),
                socket=choice(['LGA1700', 'AM5', 'AM4']),
                cores=choice([4, 6, 8, 12, 16, 24]),
                threads=choice([8, 12, 16, 24, 32]),
                base_frequency=round(choice([2.5, 3.0, 3.5, 4.0]), 2),
                turbo_frequency=round(choice([4.5, 5.0, 5.5, 5.8]), 2),
                tdp=choice([65, 95, 125, 150, 170]),
                integrated_graphics=choice([True, False]),
                count_on_hand=randint(0, 50),
                possibility_order=True,
            )
        created['Процессоры'] = count
        
        for _ in range(count):
            VideoCard.objects.create(
                name=fake.unique.bothify('GPU-####'),
                title=f"{choice(['NVIDIA RTX', 'AMD RX'])} {choice(['4090', '4080', '4070', '7900', '7800'])} {choice(['Ti', 'XT', 'XTX', ''])}",
                price=randint(30000, 150000),
                manufacturer=choice(['NVIDIA', 'AMD', 'ASUS', 'MSI', 'Gigabyte']),
                gpu_model=choice(['RTX 4090', 'RTX 4080', 'RX 7900 XTX', 'RX 7800 XT']),
                vram=choice([8, 12, 16, 24]),
                vram_type=choice(['GDDR6', 'GDDR6X']),
                power_consumption=choice([200, 250, 320, 450]),
                recommended_psu=choice([650, 750, 850, 1000]),
                length=choice([240, 280, 310, 340]),
                slots=choice([2.0, 2.5, 3.0]),
                count_on_hand=randint(0, 30),
                possibility_order=True,
            )
        created['Видеокарты'] = count
        
        for _ in range(count):
            RAM.objects.create(
                name=fake.unique.bothify('RAM-####'),
                title=f"{choice(['Corsair', 'Kingston', 'G.Skill'])} {choice(['Vengeance', 'Fury', 'Trident'])} {choice(['RGB', 'Pro', 'Elite'])}",
                price=randint(3000, 20000),
                manufacturer=choice(['Corsair', 'Kingston', 'G.Skill', 'Crucial']),
                ram_type=choice(['DDR4', 'DDR5']),
                capacity=choice([8, 16, 32, 64]),
                frequency=choice([3200, 3600, 4800, 5600, 6000]),
                modules=choice([1, 2, 4]),
                cas_latency=choice(['CL16', 'CL18', 'CL30', 'CL36']),
                count_on_hand=randint(0, 100),
                possibility_order=True,
            )
        created['Оперативная память'] = count
        
        for _ in range(count):
            Storage.objects.create(
                name=fake.unique.bothify('SSD-####'),
                title=f"{choice(['Samsung', 'WD', 'Kingston'])} {choice(['980 PRO', 'Black SN850', 'KC3000'])} {choice([500, 1000, 2000])}GB",
                price=randint(3000, 25000),
                manufacturer=choice(['Samsung', 'WD', 'Kingston', 'Crucial']),
                storage_type=choice(['SSD_M2', 'SSD_SATA', 'HDD']),
                capacity=choice([256, 500, 1000, 2000, 4000]),
                read_speed=choice([3500, 5000, 7000]),
                write_speed=choice([3000, 4500, 6500]),
                count_on_hand=randint(0, 80),
                possibility_order=True,
            )
        created['Накопители'] = count
        
        for _ in range(count):
            Cooler.objects.create(
                name=fake.unique.bothify('COOL-####'),
                title=f"{choice(['Noctua', 'be quiet!', 'Cooler Master'])} {fake.word().upper()} {choice(['RGB', 'Black', 'White'])}",
                price=randint(2000, 15000),
                manufacturer=choice(['Noctua', 'be quiet!', 'Cooler Master', 'Arctic']),
                cooler_type=choice(['AIR', 'LIQUID']),
                compatible_sockets='LGA1700,AM5,AM4',
                tdp_rating=choice([120, 150, 180, 220, 280]),
                height=choice([155, 165, 175]) if choice([True, False]) else None,
                radiator_size=choice([240, 280, 360]) if choice([True, False]) else None,
                count_on_hand=randint(0, 60),
                possibility_order=True,
            )
        created['Кулеры'] = count
        
        for _ in range(count):
            PowerSupply.objects.create(
                name=fake.unique.bothify('PSU-####'),
                title=f"{choice(['Corsair', 'Seasonic', 'EVGA'])} {choice([650, 750, 850, 1000])}W {choice(['80+ Gold', '80+ Platinum'])}",
                price=randint(5000, 25000),
                manufacturer=choice(['Corsair', 'Seasonic', 'EVGA', 'be quiet!']),
                wattage=choice([550, 650, 750, 850, 1000, 1200]),
                efficiency=choice(['80+ Bronze', '80+ Gold', '80+ Platinum', '80+ Titanium']),
                modular=choice([True, False]),
                form_factor='ATX',
                count_on_hand=randint(0, 50),
                possibility_order=True,
            )
        created['Блоки питания'] = count
        
        for _ in range(count):
            Case.objects.create(
                name=fake.unique.bothify('CASE-####'),
                title=f"{choice(['NZXT', 'Fractal Design', 'Lian Li'])} {fake.word().upper()} {choice(['RGB', 'Mesh', 'Glass'])}",
                price=randint(4000, 20000),
                manufacturer=choice(['NZXT', 'Fractal Design', 'Lian Li', 'Corsair']),
                form_factor=choice(['ATX', 'mATX', 'ITX']),
                max_gpu_length=choice([320, 360, 400]),
                max_cooler_height=choice([165, 175, 185]),
                psu_included=choice([True, False]),
                count_on_hand=randint(0, 40),
                possibility_order=True,
            )
        created['Корпуса'] = count
        
        self.stdout.write(self.style.SUCCESS('\n=== Создано компонентов ==='))
        for component, cnt in created.items():
            self.stdout.write(self.style.SUCCESS(f'{component}: {cnt}'))
