@echo off
echo ====================================
echo Заполнение базы данных NexusShop
echo ====================================
echo.

echo [1/4] Создание компонентов...
python manage.py populate_components --count 20
if %errorlevel% neq 0 (
    echo Ошибка при создании компонентов!
    exit /b 1
)
echo.

echo [2/4] Создание компьютеров...
python manage.py populate_computers --pc 15 --notebooks 10 --workstations 5 --servers 5
if %errorlevel% neq 0 (
    echo Ошибка при создании компьютеров!
    exit /b 1
)
echo.

echo [3/4] Создание пользователей...
python manage.py populate_users --count 20 --admins 2
if %errorlevel% neq 0 (
    echo Ошибка при создании пользователей!
    exit /b 1
)
echo.

echo [4/4] Создание заказов и корзин...
python manage.py populate_user_db --count 20 --admins 2 --baskets 15 --favorites 10 --orders 20
if %errorlevel% neq 0 (
    echo Ошибка при создании заказов!
    exit /b 1
)
echo.

echo ====================================
echo База данных успешно заполнена!
echo ====================================
echo.
echo Доступы:
echo - Админка: http://127.0.0.1:8000/admin/
echo - Пароли пользователей: password123
echo - Пароли админов: admin123
echo.
pause
