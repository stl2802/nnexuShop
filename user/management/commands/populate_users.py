from django.core.management.base import BaseCommand
from faker import Faker
from user.models import User


class Command(BaseCommand):
    help = 'Заполняет БД фейковыми пользователями'

    def add_arguments(self, parser):
        parser.add_argument('--count', type=int, default=10, help='Количество пользователей')
        parser.add_argument('--admins', type=int, default=0, help='Количество админов')

    def handle(self, *args, **options):
        fake = Faker('ru_RU')
        count = options['count']
        admins_count = options['admins']
        
        created = 0
        
        # Создаем обычных пользователей
        for i in range(count):
            try:
                user = User.objects.create_user(
                    username=fake.unique.user_name(),
                    email=fake.unique.email(),
                    password='password123',
                    first_name=fake.first_name(),
                    last_name=fake.last_name(),
                    phone=fake.phone_number(),
                    birth_date=fake.date_of_birth(minimum_age=18, maximum_age=80),
                    role=fake.random_element(['client', 'manager']),
                )
                created += 1
                self.stdout.write(f'Создан пользователь: {user.email}')
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'Ошибка: {e}'))
        
        # Создаем админов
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
                created += 1
                self.stdout.write(f'Создан админ: {admin.email}')
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'Ошибка: {e}'))
        
        self.stdout.write(self.style.SUCCESS(f'\nВсего создано: {created} пользователей'))
        self.stdout.write(self.style.WARNING('Пароль для всех: password123 (админы: admin123)'))
