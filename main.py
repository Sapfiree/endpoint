from fastapi import FastAPI, HTTPException
from database import init_db, add_task

# Создаем экземпляр FastAPI приложения
app = FastAPI(title="Task API", description="API для добавления задач")


# Инициализируем базу данных при запуске приложения
@app.on_event("startup")
def startup_event():
    """
    Функция запускается автоматически при старте приложения
    Инициализирует базу данных - создает таблицу если не существует
    """
    print("Запуск приложения...")
    init_db()
    print("Приложение готово к работе")


@app.get("/add-task")
async def add_task_endpoint(last_name: str):
    """
    Эндпоинт для добавления новой задачи

    Args:
        last_name (str): Название задачи (передается как query-параметр)

    Returns:
        dict: JSON ответ с результатом операции

    Examples:
        GET /add-task?last_name=купить молоко
    """
    # Проверяем что last_name не пустой
    if not last_name or not last_name.strip():
        raise HTTPException(
            status_code=400,
            detail="Параметр last_name не может быть пустым"
        )

    # Убираем лишние пробелы
    cleaned_last_name = last_name.strip()

    # Пытаемся добавить задачу в базу данных
    success = add_task(cleaned_last_name)

    if success:
        return {
            "status": "success",
            "message": f"Задача '{cleaned_last_name}' успешно добавлена",
            "task_name": cleaned_last_name
        }
    else:
        raise HTTPException(
            status_code=500,
            detail="Ошибка при добавлении задачи в базу данных"
        )


@app.get("/")
async def root():
    """
    Корневой эндпоинт - просто приветствие
    """
    return {
        "message": "Task API работает!",
        "endpoints": {
            "add_task": "GET /add-task?last_name=ваша задача"
        }
    }


# Блок для запуска сервера через uvicorn
if __name__ == "__main__":
    import uvicorn

    # Запускаем сервер на localhost:8000
    uvicorn.run(
        "main:app",  # модуль:экземпляр_приложения
        host="0.0.0.0",  # слушаем все интерфейсы
        port=8000,  # порт
        reload=True  # автоматическая перезагрузка при изменениях
    )