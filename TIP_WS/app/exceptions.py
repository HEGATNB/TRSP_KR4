#   Задание 10.1 - Пользовательские классы исключений
from fastapi import HTTPException

class CustomExceptionA(HTTPException):
    # Исключение для ошибок валидации бизнес-логики
    def __init__(self, detail: str = "Business logic validation failed"):
        super().__init__(status_code=400, detail=detail)

class CustomExceptionB(HTTPException):
    # Исключение для ошибок ресурса не найден
    def __init__(self, detail: str = "Resource not found"):
        super().__init__(status_code=404, detail=detail)

class ProductNotFoundError(CustomExceptionB):
    # Продукт не найден
    def __init__(self, product_id: int):
        super().__init__(detail=f"Product with id {product_id} not found")

class InsufficientStockError(CustomExceptionA):
    # Недостаточно товара на складе
    def __init__(self, product_id: int, available: int, requested: int):
        super().__init__(detail=f"Insufficient stock for product {product_id}. Available: {available}, Requested: {requested}")