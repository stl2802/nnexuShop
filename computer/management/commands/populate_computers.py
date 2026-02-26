from django.core.management.base import BaseCommand
from faker import Faker
from components.models import Case, Cooler, Processor, VideoCard, RAM, Motherboard, PowerSupply, Storage
from computer.models import PC, Notebook, WorkStation, Server
from random import choice


class Command(BaseCommand):
    help = 'Заполняет БД фейковыми компьютерами'

    def add_arguments(self, parser):
        parser.add_argument('--pc', type=int, default=10, help='Количество ПК')
        parser.add_argument('--notebooks', type=int, default=10, help='Количество ноутбуков')
        parser.add_argument('--workstations', type=int, default=5, help='Количество рабочих станций')
        parser.add_argument('--servers', type=int, default=5, help='Количество серверов')

    def handle(self, *args, **options):
        fake = Faker('ru_RU')

        components = {
            'cases': list(Case.objects.all()),
            'coolers': list(Cooler.objects.all()),
            'processors': list(Processor.objects.all()),
            'video_cards': list(VideoCard.objects.all()),
            'rams': list(RAM.objects.all()),
            'motherboards': list(Motherboard.objects.all()),
            'power_supplies': list(PowerSupply.objects.all()),
            'storages': list(Storage.objects.all()),
        }
        
        missing = [k for k, v in components.items() if not v]
        if missing:
            self.stdout.write(self.style.ERROR(f'Отсутствуют компоненты: {", ".join(missing)}'))
            return
        
        created = {'pc': 0, 'notebooks': 0, 'workstations': 0, 'servers': 0}
        
        for i in range(options['pc']):
            try:
                pc = PC.objects.create(
                    name=f"Gaming PC {fake.word().title()}",
                    description=fake.text(max_nb_chars=200),
                    status=choice(['available', 'assembling', 'delivery']),
                    is_available=True,
                    motherboard=choice(components['motherboards']),
                    processor=choice(components['processors']),
                    video_card=choice(components['video_cards']),
                    ram=choice(components['rams']),
                    storage=choice(components['storages']),
                    cooler=choice(components['coolers']),
                    power_supply=choice(components['power_supplies']),
                    case=choice(components['cases']),
                )
                created['pc'] += 1
                self.stdout.write(f'Создан ПК: {pc.name} ({pc.price} ₽)')
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'Ошибка ПК: {e}'))
        
        for i in range(options['notebooks']):
            try:
                notebook = Notebook.objects.create(
                    name=f"Notebook {fake.word().title()}",
                    description=fake.text(max_nb_chars=200),
                    status=choice(['available', 'assembling']),
                    is_available=True,
                    processor=choice(components['processors']),
                    video_card=choice(components['video_cards']),
                    ram=choice(components['rams']),
                    storage=choice(components['storages']),
                    screen_size=choice([13.3, 14.0, 15.6, 17.3]),
                    screen_resolution=choice(['1920x1080', '2560x1440', '3840x2160']),
                    battery_capacity=choice([45, 56, 68, 80, 99]),
                    weight=round(choice([1.2, 1.5, 1.8, 2.1, 2.5]), 2),
                )
                created['notebooks'] += 1
                self.stdout.write(f'✓ Создан ноутбук: {notebook.name} ({notebook.price} ₽)')
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'✗ Ошибка ноутбук: {e}'))
        
        for i in range(options['workstations']):
            try:
                ws = WorkStation.objects.create(
                    name=f"WorkStation {fake.word().title()}",
                    description=fake.text(max_nb_chars=200),
                    status='available',
                    is_available=True,
                    motherboard=choice(components['motherboards']),
                    processor=choice(components['processors']),
                    video_card=choice(components['video_cards']),
                    ram=choice(components['rams']),
                    storage=choice(components['storages']),
                    cooler=choice(components['coolers']),
                    power_supply=choice(components['power_supplies']),
                    case=choice(components['cases']),
                    ecc_memory=choice([True, False]),
                    raid_support=choice([True, False]),
                )
                created['workstations'] += 1
                self.stdout.write(f'Создана рабочая станция: {ws.name} ({ws.price} ₽)')
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'Ошибка рабочая станция: {e}'))
        
        for i in range(options['servers']):
            try:
                server = Server.objects.create(
                    name=f"Server {fake.word().title()}",
                    description=fake.text(max_nb_chars=200),
                    status='available',
                    is_available=True,
                    motherboard=choice(components['motherboards']),
                    processor=choice(components['processors']),
                    video_card=choice(components['video_cards']),
                    ram=choice(components['rams']),
                    storage=choice(components['storages']),
                    power_supply=choice(components['power_supplies']),
                    case=choice(components['cases']),
                    rack_units=choice([1, 2, 4]),
                    redundant_psu=choice([True, False]),
                    hot_swap_support=choice([True, False]),
                )
                created['servers'] += 1
                self.stdout.write(f'Создан сервер: {server.name} ({server.price} ₽)')
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'✗ Ошибка сервер: {e}'))
        
        self.stdout.write(self.style.SUCCESS(f'\n=== Итого ==='))
        self.stdout.write(self.style.SUCCESS(f'ПК: {created["pc"]}'))
        self.stdout.write(self.style.SUCCESS(f'Ноутбуки: {created["notebooks"]}'))
        self.stdout.write(self.style.SUCCESS(f'Рабочие станции: {created["workstations"]}'))
        self.stdout.write(self.style.SUCCESS(f'Серверы: {created["servers"]}'))
