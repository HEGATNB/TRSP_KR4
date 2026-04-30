# Задание 10.1 и 10.2 - Pydantic модели для валидации
from pydantic import BaseModel, Field, conint, constr, EmailStr
from typing import Optional

# Задание 10.1 - Модель ответа ошибки
class ErrorResponse(BaseModel):
    status_code: int
    error_type: str
    message: str
    detail: Optional[str] = None

# Задание 9.1 - Схемы для Product
class ProductCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    price: float = Field(..., gt=0)
    count: int = Field(..., ge=0)
    description: Optional[str] = Field(None, max_length=1000)

class ProductResponse(BaseModel):
    id: int
    title: str
    price: float
    count: int
    description: str
    
    class Config:
        from_attributes = True

class ProductUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    price: Optional[float] = Field(None, gt=0)
    count: Optional[int] = Field(None, ge=0)
    description: Optional[str] = Field(None, max_length=1000)

# Задание 10.2 - Модель пользователя с валидацией
class User(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    age: conint(gt=18, lt=150)  # greater than 18
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    phone: Optional[str] = 'Unknown'