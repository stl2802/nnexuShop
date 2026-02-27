from django.core.management.base import BaseCommand
from faker import Faker
from django.contrib.contenttypes.models import ContentType
from user.models import User
from computer.models import PC, Notebook, WorkStation, Server
from user.models import Order, Basket, BasketItem, Favorite
from decimal import Decimal
import random


class Command(BaseCommand):
    help = 'Заполняет БД пользователями, корзинами, избранным и заказами'

    def add_arguments(self, parser):
        parser.add_argument('--count', type=int, default=10, help='Количество пользователей')
        parser.add_argument('--admins', type=int, default=0, help='Количество админов')
        parser.add_argument('--orders', type=int, default=0, help='Количество заказов')
        parser.add_argument('--baskets', type=int, default=0, help='Количество корзин')
        parser.add_argument('--favorites', type=int, default=0, help='Количество записей в избранное')

    def handle(self, *args, **options):
        fake = Faker('ru_RU')
        
        count = options['count']
        admins_count = options['admins']
        orders_count = options['orders']
        baskets_count = options['baskets']
        favorites_count = options['favorites']
        
        created_users = 0
        created_baskets = 0
        created_favorites = 0
        created_orders = 0
        
        # 1. Получаем все доступные товары
        products = list(PC.objects.filter(is_available=True)) + \
                   list(Notebook.objects.filter(is_available=True)) + \
                   list(WorkStation.objects.filter(is_available=True)) + \
                   list(Server.objects.filter(is_available=True))
        
        if not products:
            self.stdout.write(self.style.WARNING('Нет доступных товаров в базе. Сначала запустите populate_computers'))
            return

        # 2. Создаем пользователей
        self.stdout.write('Создаем пользователей...')
        for i in range(count):
            try:
                User.objects.create_user(
                    username=fake.unique.user_name(),
                    email=fake.unique.email(),
                    password='password123',
                    first_name=fake.first_name(),
                    last_name=fake.last_name(),
                    phone=fake.phone_number(),
                    birth_date=fake.date_of_birth(minimum_age=18, maximum_age=80),
                    role=fake.random_element(['client', 'manager']),
                )
                created_users += 1
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'Ошибка пользователя: {e}'))
        
        # 3. Создаем админов
        self.stdout.write('Создаем админов...')
        for i in range(admins_count):
            try:
                admin = User.objects.create_superuser(
                    username=fake.unique.user_name(),
                    email=fake.unique.email(),
                    password='admin123',
                    first_name=fake.first_name(),
                    last_name=fake.last_name(),
                    phone=fake.phone_number(),
                    birth_date=fake.date_of_birth(minimum_age=25, maximum_age=60),
                )
                admin.role = 'admin'
                admin.save()
                created_users += 1
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'Ошибка админа: {e}'))

        # Получаем клиентов для привязки данных
        clients = list(User.objects.filter(role='client'))
        if not clients:
            self.stdout.write(self.style.WARNING('Нет клиентов для создания корзин и заказов'))
            return

        # 4. Создаем корзины
        if baskets_count > 0:
            self.stdout.write(f'Создаем {baskets_count} корзин...')
            for i in range(baskets_count):
                try:
                    user = random.choice(clients)
                    basket, _ = Basket.objects.get_or_create(user=user)
                    
                    items_count = random.randint(1, 3)
                    for _ in range(items_count):
                        product = random.choice(products)
                        quantity = random.randint(1, 2)
                        
                        ct = ContentType.objects.get_for_model(product.__class__)
                        
                        BasketItem.objects.get_or_create(
                            basket=basket,
                            content_type=ct,
                            object_id=product.id,
                            defaults={'quantity': quantity}
                        )
                    created_baskets += 1
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f'Ошибка корзины: {e}'))

        # 5. Создаем избранное
        if favorites_count > 0:
            self.stdout.write(f'Создаем {favorites_count} записей в избранное...')
            for i in range(min(favorites_count, len(clients))):
                try:
                    user = clients[i]
                    product = random.choice(products)
                    ct = ContentType.objects.get_for_model(product.__class__)
                    
                    Favorite.objects.update_or_create(
                        user=user,
                        defaults={
                            'content_type': ct,
                            'object_id': product.id,
                        }
                    )
                    created_favorites += 1
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f'Ошибка избранного: {e}'))

        # 6. Создаем заказы
        if orders_count > 0:
            self.stdout.write(f'Создаем {orders_count} заказов...')
            for i in range(orders_count):
                try:
                    user = random.choice(clients)
                    product = random.choice(products)
                    quantity = random.randint(1, 2)
                    total_price = product.price * quantity
                    
                    ct = ContentType.objects.get_for_model(product.__class__)
                    
                    Order.objects.create(
                        user=user,
                        status=random.choice(['confirmed', 'shipped', 'delivered']),
                        total_price=total_price,
                        content_type=ct,
                        object_id=product.id,
                        shipping_address=fake.address(),
                        shipping_method=random.choice(['Курьер', 'Почта России', 'СДЭК', 'Самовывоз']),
                        payment_method=random.choice(['карта', 'наличные', 'онлайн', 'при получении']),
                    )
                    created_orders += 1
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f'Ошибка заказа: {e}'))

        # Итоговый отчет
        self.stdout.write('\n' + '=' * 50)
        self.stdout.write(self.style.SUCCESS('Заполнение завершено'))
        self.stdout.write(f'Пользователей создано: {created_users}')
        self.stdout.write(f'Корзин обновлено: {created_baskets}')
        self.stdout.write(f'Записей в избранном: {created_favorites}')
        self.stdout.write(f'Заказов создано: {created_orders}')
        self.stdout.write(self.style.WARNING('\nПароли:'))
        self.stdout.write('   Пользователи: password123')
        self.stdout.write('   Админы: admin123')
        self.stdout.write('=' * 50)