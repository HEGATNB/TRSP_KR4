# Задание 10.2 - Роутер для пользователей с валидацией
from fastapi import APIRouter, HTTPException, status
from app.schemas import User
from typing import Dict

router = APIRouter(prefix="/users", tags=["users"])

# In-memory хранилище для пользователей (для демонстрации)
users_db: Dict[int, dict] = {}
user_id_counter = 1

@router.post("/register", status_code=status.HTTP_201_CREATED)
def register_user(user: User):
    """Задание 10.2 - Регистрация пользователя с валидацией"""
    global user_id_counter
    
    # Проверка на существование пользователя с таким email
    for existing_user in users_db.values():
        if existing_user["email"] == user.email:
            raise HTTPException(status_code=400, detail="Email already registered")
    
    # Создание пользователя
    user_dict = user.model_dump()
    users_db[user_id_counter] = user_dict
    user_id_counter += 1
    
    return {"message": "User registered successfully", "user_id": user_id_counter - 1}

@router.get("/{user_id}")
def get_user(user_id: int):
    """Задание 10.2 - Получение пользователя по ID"""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    
    user_data = users_db[user_id].copy()
    user_data.pop("password")  # Не возвращаем пароль
    return user_data

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int):
    """Задание 10.2 - Удаление пользователя"""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    
    del users_db[user_id]
    return None