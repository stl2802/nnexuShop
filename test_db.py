import psycopg2

try:
    conn = psycopg2.connect(
        host='127.0.0.1',
        database='nexuShop',
        user='stl2802',
        password='simple123',
        port=5432
    )
    print("✓ Подключение успешно!")
    conn.close()
except Exception as e:
    print(f"✗ Ошибка: {e}")