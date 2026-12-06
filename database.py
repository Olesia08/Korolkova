import sqlite3
import random


def create_db():
    # Подключаемся к базе (если файла нет, он создастся)
    conn = sqlite3.connect('dryer.db')
    cursor = conn.cursor()

    # Создаем таблицу для датчиков
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sensors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            temperature REAL,
            humidity REAL
        )
    ''')

    # Очищаем старые данные (чтобы при каждом запуске были новые случайные числа)
    cursor.execute('DELETE FROM sensors')

    # Заполняем случайными числами (имитация)
    for _ in range(5):
        temp = round(random.uniform(20.0, 90.0), 1)
        hum = round(random.uniform(30.0, 80.0), 1)
        cursor.execute('INSERT INTO sensors (temperature, humidity) VALUES (?, ?)', (temp, hum))

    conn.commit()
    conn.close()
    print("✅ База данных создана и заполнена случайными числами!")


def show_schema():
    conn = sqlite3.connect('dryer.db')
    cursor = conn.cursor()

    # Получаем информацию о таблице
    cursor.execute("PRAGMA table_info(sensors)")
    columns = cursor.fetchall()

    print("\n=== СТРУКТУРА БАЗЫ ДАННЫХ ===")
    print("Таблица: sensors")
    print("-" * 35)
    print(f"{'ID':<5} | {'Поле':<15} | {'Тип':<10}")
    print("-" * 35)

    for col in columns:
        col_id, col_name, col_type = col[0], col[1], col[2]
        print(f"{col_id:<5} | {col_name:<15} | {col_type:<10}")

    conn.close()
    print("=" * 35)


if __name__ == "__main__":
    create_db()
    show_schema()