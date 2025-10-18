import sqlite3
from datetime import datetime


def init_db():
    """
    Инициализация базы данных - создает таблицу tasks если она не существует
    Структура таблицы:
    - id: уникальный идентификатор (автоинкремент)
    - last_name: текст задачи
    - created_at: дата и время создания записи
    """
    try:
        # Подключаемся к базе данных (файл tasks.db будет создан автоматически)
        conn = sqlite3.connect('tasks.db')
        cursor = conn.cursor()

        # SQL запрос для создания таблицы
        create_table_query = """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            last_name TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """

        # Выполняем запрос
        cursor.execute(create_table_query)

        # Сохраняем изменения
        conn.commit()
        print("База данных инициализирована успешно")

    except sqlite3.Error as e:
        print(f"Ошибка при инициализации базы данных: {e}")
    finally:
        # Всегда закрываем соединение
        if conn:
            conn.close()


def add_task(last_name):
    """
    Добавляет новую задачу в базу данных

    Args:
        last_name (str): Название задачи для добавления

    Returns:
        bool: True если успешно, False если ошибка
    """
    try:
        # Подключаемся к базе данных
        conn = sqlite3.connect('tasks.db')
        cursor = conn.cursor()

        # SQL запрос для вставки данных
        insert_query = "INSERT INTO tasks (last_name) VALUES (?)"

        # Выполняем запрос с параметром
        cursor.execute(insert_query, (last_name,))

        # Сохраняем изменения
        conn.commit()
        print(f"Задача '{last_name}' добавлена успешно")
        return True

    except sqlite3.Error as e:
        print(f"Ошибка при добавлении задачи: {e}")
        return False
    finally:
        # Всегда закрываем соединение
        if conn:
            conn.close()