@echo off
chcp 65001 > nul
setlocal enabledelayedexpansion

:: ========================================
:: Контрольная работа №4 - Полная проверка
:: ========================================

title Контрольная работа №4 - Проверка

:: Создаем файл лога
set "LOG_FILE=debug.log"
echo ======================================== > "%LOG_FILE%"
echo Лог проверки от %date% %time% >> "%LOG_FILE%"
echo ======================================== >> "%LOG_FILE%"
echo. >> "%LOG_FILE%"

set "SCRIPT_DIR=%~dp0"
cd /d "%SCRIPT_DIR%"
echo [INFO] Текущая директория: %CD% >> "%LOG_FILE%"

:: Проверка наличия папки проекта
if not exist "TIP_WS\" (
    echo.
    echo [ОШИБКА] Папка TIP_WS не найдена!
    echo [ОШИБКА] Папка TIP_WS не найдена! >> "%LOG_FILE%"
    echo Скрипт должен находиться рядом с папкой TIP_WS
    echo.
    pause
    exit /b 1
)

cd TIP_WS
echo [INFO] Переход в папку: %CD% >> "%LOG_FILE%"
echo Переход в папку: %CD%
echo.

:menu
cls
echo.
echo ============================================================================
echo                     Контрольная работа №4 - Проверка
echo ============================================================================
echo.
echo Задания: 9.1 (миграции) ^| 10.1 (исключения) ^| 10.2 (валидация) ^| 11.1-11.2 (тесты)
echo.
echo [0] ВСЕ ПРОВЕРКИ (полное тестирование)
echo.
echo [1] Установка зависимостей
echo [2] Настройка и применение миграций (Задание 9.1)
echo [3] Проверка наличия поля description (Задание 9.1)
echo [4] Запуск всех тестов (Задания 11.1 и 11.2)
echo [5] Запуск тестов продуктов (Задание 11.1)
echo [6] Запуск асинхронных тестов (Задание 11.2)
echo [7] Проверка обработки ошибок (Задания 10.1-10.2)
echo [8] Запуск приложения (ручная проверка)
echo.
echo [9] Очистка и сброс (удаление БД и миграций)
echo [x] Выход
echo.
echo ============================================================================
echo.

set /p choice="Выберите пункт меню (0-9, x): "
echo [MENU] Выбран пункт %choice% >> "%LOG_FILE%"

if "%choice%"=="0" goto full_check
if "%choice%"=="1" goto install_deps
if "%choice%"=="2" goto setup_migrations
if "%choice%"=="3" goto check_description
if "%choice%"=="4" goto run_all_tests
if "%choice%"=="5" goto run_products_tests
if "%choice%"=="6" goto run_async_tests
if "%choice%"=="7" goto check_exceptions
if "%choice%"=="8" goto run_app
if "%choice%"=="9" goto clean_all
if /i "%choice%"=="x" goto exit
echo Неверный выбор!
pause > nul
goto menu

:: ========================================
:: ПОЛНАЯ ПРОВЕРКА
:: ========================================
:full_check
cls
echo.
echo ============================================================================
echo                       ЗАПУСК ПОЛНОЙ ПРОВЕРКИ
echo ============================================================================
echo.
echo [FULL] Запуск полной проверки >> "%LOG_FILE%"

call :install_deps
if errorlevel 1 (
    echo [FULL] Ошибка установки зависимостей >> "%LOG_FILE%"
    echo.
    echo [ОШИБКА] Установка зависимостей не удалась
    pause > nul
    goto menu
)

call :setup_migrations
if errorlevel 1 (
    echo [FULL] Ошибка настройки миграций >> "%LOG_FILE%"
    echo.
    echo [ОШИБКА] Настройка миграций не удалась
    pause > nul
    goto menu
)

call :check_description
call :run_all_tests

echo.
echo ============================================================================
echo                     ПОЛНАЯ ПРОВЕРКА ЗАВЕРШЕНА
echo ============================================================================
echo.
echo [FULL] Полная проверка завершена >> "%LOG_FILE%"
pause > nul
goto menu

:: ========================================
:: 1. Установка зависимостей (ИСПРАВЛЕНА)
:: ========================================
:install_deps
cls
echo.
echo ============================================================================
echo                          УСТАНОВКА ЗАВИСИМОСТЕЙ
echo ============================================================================
echo.
echo [1] Начало установки зависимостей >> "%LOG_FILE%"

:: Проверка наличия requirements.txt
if not exist "requirements.txt" (
    echo [1] ОШИБКА: requirements.txt не найден! >> "%LOG_FILE%"
    echo [ОШИБКА] Файл requirements.txt не найден в папке %CD%
    echo.
    echo Убедитесь, что файл requirements.txt находится в папке TIP_WS
    echo.
    pause
    exit /b 1
)
echo [1] requirements.txt найден >> "%LOG_FILE%"

:: Проверка Python
python --version > nul 2>&1
if errorlevel 1 (
    echo [1] ОШИБКА: Python не установлен >> "%LOG_FILE%"
    echo [ОШИБКА] Python не установлен
    pause
    exit /b 1
)
echo [1] Python найден >> "%LOG_FILE%"
echo [OK] Python найден:
python --version
echo.

:: Создание виртуального окружения
if not exist "venv\" (
    echo [1] Создание виртуального окружения... >> "%LOG_FILE%"
    python -m venv venv
    if errorlevel 1 (
        echo [1] ОШИБКА: Не удалось создать venv >> "%LOG_FILE%"
        echo [ОШИБКА] Не удалось создать виртуальное окружение
        pause
        exit /b 1
    )
    echo [1] Виртуальное окружение создано >> "%LOG_FILE%"
    echo [OK] Виртуальное окружение создано
) else (
    echo [1] Виртуальное окружение уже существует >> "%LOG_FILE%"
    echo [OK] Виртуальное окружение существует
)
echo.

:: Активация виртуального окружения (Правильный путь)
echo [1] Активация виртуального окружения... >> "%LOG_FILE%"
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
    echo [1] activate.bat выполнен >> "%LOG_FILE%"
) else (
    echo [1] ОШИБКА: activate.bat не найден! >> "%LOG_FILE%"
    echo [ОШИБКА] Не найден venv\Scripts\activate.bat
    pause
    exit /b 1
)

:: Проверка активации
where python > nul 2>&1
echo [1] Путь к python после активации: >> "%LOG_FILE%"
where python >> "%LOG_FILE%" 2>&1

echo [OK] Виртуальное окружение активировано
echo.

:: Установка зависимостей
echo [1] Установка зависимостей... >> "%LOG_FILE%"
echo Установка зависимостей (это может занять несколько минут)...
pip install -r requirements.txt
if errorlevel 1 (
    echo [1] ОШИБКА: pip install не удался >> "%LOG_FILE%"
    echo [ОШИБКА] Не удалось установить зависимости
    echo.
    echo Попробуйте выполнить вручную:
    echo   cd TIP_WS
    echo   venv\Scripts\activate
    echo   pip install -r requirements.txt
    echo.
    pause
    exit /b 1
)

echo [1] Зависимости успешно установлены >> "%LOG_FILE%"
echo [OK] Зависимости установлены
echo.
echo [1] Завершение установки зависимостей >> "%LOG_FILE%"
echo Нажмите любую клавишу для возврата в меню...
pause > nul
goto menu

:: ========================================
:: 2. Настройка миграций (ИСПРАВЛЕНА)
:: ========================================
:setup_migrations
cls
echo.
echo ============================================================================
echo                    НАСТРОЙКА МИГРАЦИЙ (Задание 9.1)
echo ============================================================================
echo.
echo [2] Начало настройки миграций >> "%LOG_FILE%"

if not exist "venv\" (
    echo [2] ОШИБКА: venv не найден >> "%LOG_FILE%"
    echo [ОШИБКА] Виртуальное окружение не найдено
    echo Сначала выполните пункт 1 "Установка зависимостей"
    pause
    exit /b 1
)

:: Активация venv
call venv\Scripts\activate.bat
echo [2] venv активирован >> "%LOG_FILE%"

:: Проверка что alembic установлен
where alembic > nul 2>&1
if errorlevel 1 (
    echo [2] ОШИБКА: alembic не найден! >> "%LOG_FILE%"
    echo [ОШИБКА] Alembic не установлен. Выполните пункт 1.
    pause
    exit /b 1
)
echo [2] alembic найден >> "%LOG_FILE%"

:: Удаление старой БД
if exist "test.db" (
    del /q test.db
    echo [2] test.db удален >> "%LOG_FILE%"
)
echo [1/5] База данных очищена

:: Проверка структуры
if not exist "app\models.py" (
    echo [2] ОШИБКА: app\models.py не найден >> "%LOG_FILE%"
    echo [ОШИБКА] app\models.py не найден
    pause
    exit /b 1
)
echo [2/5] Структура проекта OK

:: Инициализация Alembic
if not exist "migrations\" (
    alembic init migrations
    echo [2] Alembic инициализирован >> "%LOG_FILE%"
    echo [3/5] Alembic инициализирован
) else (
    echo [2] Alembic уже инициализирован >> "%LOG_FILE%"
    echo [3/5] Alembic уже инициализирован
)

:: Создание миграций
echo [4/5] Создание и применение миграций...
echo [2] Создание миграций... >> "%LOG_FILE%"
alembic revision --autogenerate -m "create products table"
alembic revision --autogenerate -m "add description to products"
alembic upgrade head

echo [2] Миграции применены >> "%LOG_FILE%"

:: Добавление тестовых данных
echo [5/5] Добавление тестовых данных...
echo [2] Добавление тестовых данных... >> "%LOG_FILE%"
python -c "from app.database import SessionLocal; from app.models import Product; db=SessionLocal(); [db.add(Product(title=f'Товар{i}', price=i*100, count=10, description='Тест')) for i in range(1,4)]; db.commit(); db.close()" 2>nul

echo.
echo ============================================================================
echo                    МИГРАЦИИ ЗАВЕРШЕНЫ
echo ============================================================================
echo.
echo [2] Настройка миграций завершена >> "%LOG_FILE%"
pause > nul
goto menu

:: ========================================
:: 3. Проверка поля description (ИСПРАВЛЕНА)
:: ========================================
:check_description
cls
echo.
echo ============================================================================
echo              ПРОВЕРКА ПОЛЯ DESCRIPTION (Задание 9.1)
echo ============================================================================
echo.
echo [3] Начало проверки поля description >> "%LOG_FILE%"

if not exist "test.db" (
    echo [3] ОШИБКА: test.db не найден >> "%LOG_FILE%"
    echo [ОШИБКА] База данных test.db не найдена!
    echo.
    echo Сначала выполните пункт 2 "Настройка миграций"
    echo.
    goto check_desc_pause
)

echo [3] test.db найден >> "%LOG_FILE%"
echo Проверка структуры таблицы products...
echo.

echo [3] Запуск Python скрипта >> "%LOG_FILE%"
python -c "
import sqlite3
try:
    conn = sqlite3.connect('test.db')
    cursor = conn.cursor()
    cursor.execute('PRAGMA table_info(products)')
    columns = cursor.fetchall()

    print('=' * 50)
    print('Таблица products - список колонок:')
    print('=' * 50)
    for col in columns:
        print(f'  - {col[1]} ({col[2]})')
    print('=' * 50)
    print()

    has_description = False
    for col in columns:
        if col[1] == 'description':
            has_description = True
            break

    if has_description:
        print('[OK] Поле DESCRIPTION найдено!')
        print()
        print('  Задание 9.1 выполнено успешно!')
    else:
        print('[ОШИБКА] Поле DESCRIPTION НЕ НАЙДЕНО!')
        print()
        print('Решение: Выполните пункт 2 меню')

    conn.close()
except Exception as e:
    print(f'[ОШИБКА] {e}')
"

:check_desc_pause
echo.
echo ============================================================================
echo.
echo Нажмите любую клавишу для возврата в меню...
pause > nul
goto menu

:: ========================================
:: 4. Запуск всех тестов
:: ========================================
:run_all_tests
cls
echo.
echo ============================================================================
echo                    ЗАПУСК ВСЕХ ТЕСТОВ (11.1 и 11.2)
echo ============================================================================
echo.
echo [4] Начало запуска всех тестов >> "%LOG_FILE%"

if not exist "venv\" (
    echo [4] ОШИБКА: venv не найден >> "%LOG_FILE%"
    echo [ОШИБКА] Виртуальное окружение не найдено
    pause
    goto menu
)

call venv\Scripts\activate.bat
echo [4] venv активирован >> "%LOG_FILE%"

echo.
echo ========================================
echo ЗАДАНИЕ 11.1 - Тесты продуктов
echo ========================================
pytest tests/test_products.py -v --tb=short

echo.
echo ========================================
echo ЗАДАНИЕ 11.2 - Асинхронные тесты
echo ========================================
pytest tests/test_users_async.py -v --tb=short

echo.
echo ========================================
echo ТЕСТИРОВАНИЕ ЗАВЕРШЕНО
echo ========================================
echo.
pause > nul
goto menu

:: ========================================
:: 5. Запуск тестов продуктов
:: ========================================
:run_products_tests
cls
echo.
echo ============================================================================
echo                 ЗАПУСК ТЕСТОВ ПРОДУКТОВ (Задание 11.1)
echo ============================================================================
echo.

if not exist "venv\" (
    echo [ОШИБКА] Виртуальное окружение не найдено
    pause
    goto menu
)

call venv\Scripts\activate.bat
pytest tests/test_products.py -v --tb=short

echo.
pause > nul
goto menu

:: ========================================
:: 6. Запуск асинхронных тестов
:: ========================================
:run_async_tests
cls
echo.
echo ============================================================================
echo           ЗАПУСК АСИНХРОННЫХ ТЕСТОВ (Задание 11.2)
echo ============================================================================
echo.

if not exist "venv\" (
    echo [ОШИБКА] Виртуальное окружение не найдено
    pause
    goto menu
)

call venv\Scripts\activate.bat
pytest tests/test_users_async.py -v --tb=short

echo.
pause > nul
goto menu

:: ========================================
:: 7. Проверка обработки ошибок
:: ========================================
:check_exceptions
cls
echo.
echo ============================================================================
echo         ПРОВЕРКА ОБРАБОТКИ ОШИБОК (Задания 10.1 и 10.2)
echo ============================================================================
echo.

if not exist "venv\" (
    echo [ОШИБКА] Виртуальное окружение не найдено
    pause
    goto menu
)

call venv\Scripts\activate.bat

where curl > nul 2>&1
if errorlevel 1 (
    echo [ПРЕДУПРЕЖДЕНИЕ] curl не найден
    pause
    goto menu
)

echo Запуск сервера...
start /B uvicorn app.main:app --port 8000 > app.log 2>&1
timeout /t 5 /nobreak > nul

echo.
echo [Тест 1] ProductNotFoundError (404):
curl -s http://localhost:8000/products/99999
echo.
echo.
echo [Тест 2] InsufficientStockError (400):
curl -s -X POST http://localhost:8000/products/1/purchase/999
echo.
echo.
echo [Тест 3] Неверный возраст (422):
curl -s -X POST http://localhost:8000/users/register -H "Content-Type: application/json" -d "{\"username\":\"test\",\"age\":17,\"email\":\"test@test.com\",\"password\":\"password123\"}"
echo.
echo.
echo [Тест 4] Неверный email (422):
curl -s -X POST http://localhost:8000/users/register -H "Content-Type: application/json" -d "{\"username\":\"test\",\"age\":25,\"email\":\"invalid\",\"password\":\"password123\"}"
echo.
echo.
echo [Тест 5] Короткий пароль (422):
curl -s -X POST http://localhost:8000/users/register -H "Content-Type: application/json" -d "{\"username\":\"test\",\"age\":25,\"email\":\"test@test.com\",\"password\":\"short\"}"
echo.

taskkill /F /IM uvicorn.exe > nul 2>&1
timeout /t 2 /nobreak > nul

echo.
echo [OK] Проверка завершена
echo.
pause > nul
goto menu

:: ========================================
:: 8. Запуск приложения
:: ========================================
:run_app
cls
echo.
echo ============================================================================
echo                       ЗАПУСК ПРИЛОЖЕНИЯ
echo ============================================================================
echo.

if not exist "venv\" (
    echo [ОШИБКА] Виртуальное окружение не найдено
    pause
    goto menu
)

call venv\Scripts\activate.bat

echo.
echo Приложение: http://localhost:8000
echo Документация: http://localhost:8000/docs
echo.
echo Для остановки нажмите Ctrl+C
echo.

uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

echo.
pause > nul
goto menu

:: ========================================
:: 9. Очистка и сброс
:: ========================================
:clean_all
cls
echo.
echo ============================================================================
echo                       ОЧИСТКА И СБРОС ПРОЕКТА
echo ============================================================================
echo.
echo [ВНИМАНИЕ] Это удалит: БД, venv, логи, migrations, кэш
echo.

set /p confirm="Вы уверены? (Y/N): "
if /i not "%confirm%"=="Y" (
    echo Отменено
    pause > nul
    goto menu
)

if exist "test.db" del /q test.db
if exist "venv\" rmdir /s /q venv
if exist "migrations\" rmdir /s /q migrations
if exist "*.log" del /q *.log 2>nul
if exist "__pycache__\" rmdir /s /q __pycache__ 2>nul
if exist "app\__pycache__\" rmdir /s /q app\__pycache__ 2>nul
if exist "tests\__pycache__\" rmdir /s /q tests\__pycache__ 2>nul
if exist ".pytest_cache\" rmdir /s /q .pytest_cache 2>nul

echo.
echo [OK] Очистка завершена
echo.
pause > nul
goto menu

:: ========================================
:: Выход
:: ========================================
:exit
cls
echo.
echo ============================================================================
echo                         ДО СВИДАНИЯ!
echo ============================================================================
echo.
timeout /t 2 /norestart > nul
exit /b 0