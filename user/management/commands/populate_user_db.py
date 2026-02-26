from django.core.management.base import BaseCommand
from faker import Faker
from user.models import User, Favorite, Basket, BasketItem, Order
from computer.models import PC, Notebook, WorkStation, Server
from django.contrib.contenttypes.models import ContentType
from random import randint, choice
from decimal import Decimal


class Command(BaseCommand):
    help = 'Заполняет БД фейковыми данными пользователей, корзин, избранного и заказов'

    def add_arguments(self, parser):
        parser.add_argument('--users', type=int, default=10, help='Количество пользователей')
        parser.add_argument('--orders', type=int, default=5, help='Количество заказов на пользователя')

    def handle(self, *args, **options):
        fake = Faker('ru_RU')
        users_count = options['users']
        orders_per_user = options['orders']
        
        computers = list(PC.objects.all()) + list(Notebook.objects.all()) + \
                   list(WorkStation.objects.all()) + list(Server.objects.all())
        
        if not computers:
            self.stdout.write(self.style.ERROR('Сначала создайте компьютеры!'))
            return
        
        created_users = 0
        created_baskets = 0
        created_orders = 0
        
        for i in range(users_count):
            try:
                user = User.objects.create_user(
                    email=fake.unique.email(),
                    password='password123',
                    first_name=fake.first_name(),
                    last_name=fake.last_name(),
                    phone=fake.phone_number(),
                    birth_date=fake.date_of_birth(minimum_age=18, maximum_age=80),
                    role=choice(['client', 'manager']),
                )
                created_users += 1
                
                basket = Basket.objects.create(user=user)
                created_baskets += 1
                
                for _ in range(randint(1, 3)):
                    computer = choice(computers)
                    content_type = ContentType.objects.get_for_model(computer)
                    
                    BasketItem.objects.create(
                        basket=basket,
                        content_type=content_type,
                        object_id=computer.id,
                        quantity=randint(1, 2)
                    )
                
                for _ in range(randint(1, orders_per_user)):
                    computer = choice(computers)
                    content_type = ContentType.objects.get_for_model(computer)
                    
                    Order.objects.create(
                        user=user,
                        status=choice(['draft', 'confirmed', 'shipped', 'delivered', 'cancelled']),
                        total_price=Decimal(randint(30000, 200000)),
                        content_type=content_type,
                        object_id=computer.id,
                        shipping_address=fake.address(),
                        shipping_method=choice(['Курьер', 'Почта России', 'СДЭК', 'Самовывоз']),
                        payment_method=choice(['Наличные', 'Карта', 'Онлайн', 'При получении'])
                    )
                    created_orders += 1
                
                self.stdout.write(f'Создан пользователь: {user.email}')
                
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'Ошибка: {e}'))
        
        self.stdout.write(self.style.SUCCESS(f'\n=== Итого ==='))
        self.stdout.write(self.style.SUCCESS(f'Пользователей: {created_users}'))
        self.stdout.write(self.style.SUCCESS(f'Корзин: {created_baskets}'))
        self.stdout.write(self.style.SUCCESS(f'Заказов: {created_orders}'))
        self.stdout.write(self.style.WARNING('Пароль для всех: password123'))
