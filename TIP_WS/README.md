# Контрольная работа №4 - FastAPI проект

## Описание проекта

Проект реализует задания контрольной работы №4 по технологиям разработки серверных приложений, включая:

- **Задание 9.1**: Миграции базы данных с Alembic
- **Задание 10.1**: Пользовательская обработка ошибок
- **Задание 10.2**: Валидация данных запроса
- **Задание 11.1**: Модульные тесты с pytest
- **Задание 11.2**: Асинхронные тесты с pytest-asyncio, httpx и Faker

## Установка и запуск

### 1. Клонирование репозитория

```bash
git clone <repository-url>
cd fastapi_project
```
2. Создание виртуального окружения
```
venv\Scripts\activate  # Для Windows
```
3. Установка зависимостей
```
pip install -r requirements.txt
```
4. Настройка переменных окружения
```
cp .env.example .env
# Отредактируйте .env при необходимости
```
5. Применение миграций базы данных
```
# Инициализация Alembic (если не выполнена)
alembic init migrations
```
### Создание первой миграции (создание таблицы products)
```
alembic revision --autogenerate -m "create products table"
```
###  Применение миграции
```
alembic upgrade head
```
###  Добавление поля description (вторая миграция)
```
alembic revision --autogenerate -m "add description to products"
alembic upgrade head
```
6. Запуск приложения
```
uvicorn app.main:app --reload
```
Приложение будет доступно по адресу: http://localhost:8000
(если порт не занят)