# Задание 11.2 - Асинхронные модульные тесты с Faker
import pytest
from app.routers.users import users_db, user_id_counter

class TestUsersAsyncAPI:
    """Асинхронные тесты для пользовательских эндпоинтов"""
    
    @pytest.fixture(autouse=True)
    def clear_users_db(self):
        """Очистка in-memory хранилища перед каждым тестом"""
        users_db.clear()
        global user_id_counter
        user_id_counter = 1
        yield
        users_db.clear()
        user_id_counter = 1
    
    @pytest.mark.asyncio
    async def test_register_user_success(self, async_client, faker):
        """Тест успешной регистрации пользователя"""
        user_data = {
            "username": faker.user_name(),
            "age": faker.random_int(min=19, max=80),
            "email": faker.email(),
            "password": faker.password(length=10),
            "phone": faker.phone_number()
        }
        
        response = await async_client.post("/users/register", json=user_data)
        assert response.status_code == 201
        data = response.json()
        assert "User registered successfully" in data["message"]
        assert "user_id" in data
    
    @pytest.mark.asyncio
    async def test_register_user_invalid_age(self, async_client, faker):
        """Тест регистрации с невалидным возрастом (меньше 18)"""
        user_data = {
            "username": faker.user_name(),
            "age": 17,  # Invalid age
            "email": faker.email(),
            "password": faker.password(length=10)
        }
        
        response = await async_client.post("/users/register", json=user_data)
        assert response.status_code == 422
        data = response.json()
        assert data["error_type"] == "ValidationError"
    
    @pytest.mark.asyncio
    async def test_register_user_invalid_email(self, async_client, faker):
        """Тест регистрации с невалидным email"""
        user_data = {
            "username": faker.user_name(),
            "age": 25,
            "email": "invalid-email",
            "password": "password123"
        }
        
        response = await async_client.post("/users/register", json=user_data)
        assert response.status_code == 422
    
    @pytest.mark.asyncio
    async def test_register_user_short_password(self, async_client, faker):
        """Тест регистрации с коротким паролем"""
        user_data = {
            "username": faker.user_name(),
            "age": 25,
            "email": faker.email(),
            "password": "short"  # Too short
        }
        
        response = await async_client.post("/users/register", json=user_data)
        assert response.status_code == 422
    
    @pytest.mark.asyncio
    async def test_register_duplicate_email(self, async_client, faker):
        """Тест регистрации с дублирующимся email"""
        email = faker.email()
        
        user_data1 = {
            "username": faker.user_name(),
            "age": 25,
            "email": email,
            "password": faker.password(length=10)
        }
        
        user_data2 = {
            "username": faker.user_name(),
            "age": 30,
            "email": email,  # Same email
            "password": faker.password(length=10)
        }
        
        await async_client.post("/users/register", json=user_data1)
        response = await async_client.post("/users/register", json=user_data2)
        assert response.status_code == 400
        assert "Email already registered" in response.json()["detail"]
    
    @pytest.mark.asyncio
    async def test_get_user_success(self, async_client, faker):
        """Тест успешного получения существующего пользователя"""
        user_data = {
            "username": faker.user_name(),
            "age": 25,
            "email": faker.email(),
            "password": faker.password(length=10)
        }
        
        # Регистрируем пользователя
        register_response = await async_client.post("/users/register", json=user_data)
        user_id = register_response.json()["user_id"]
        
        # Получаем пользователя
        response = await async_client.get(f"/users/{user_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["username"] == user_data["username"]
        assert data["age"] == user_data["age"]
        assert data["email"] == user_data["email"]
        assert "password" not in data  # Пароль не должен возвращаться
    
    @pytest.mark.asyncio
    async def test_get_user_not_found(self, async_client):
        """Тест получения несуществующего пользователя (404)"""
        response = await async_client.get("/users/99999")
        assert response.status_code == 404
        assert "User not found" in response.json()["detail"]
    
    @pytest.mark.asyncio
    async def test_delete_user_success(self, async_client, faker):
        """Тест успешного удаления существующего пользователя (204)"""
        user_data = {
            "username": faker.user_name(),
            "age": 25,
            "email": faker.email(),
            "password": faker.password(length=10)
        }
        
        # Регистрируем пользователя
        register_response = await async_client.post("/users/register", json=user_data)
        user_id = register_response.json()["user_id"]
        
        # Удаляем пользователя
        response = await async_client.delete(f"/users/{user_id}")
        assert response.status_code == 204
        
        # Проверяем, что пользователь удален
        get_response = await async_client.get(f"/users/{user_id}")
        assert get_response.status_code == 404
    
    @pytest.mark.asyncio
    async def test_delete_user_not_found(self, async_client):
        """Тест повторного удаления/удаления несуществующего пользователя (404)"""
        response = await async_client.delete("/users/99999")
        assert response.status_code == 404
        assert "User not found" in response.json()["detail"]
    
    @pytest.mark.asyncio
    async def test_delete_user_twice(self, async_client, faker):
        """Тест повторного удаления того же пользователя"""
        user_data = {
            "username": faker.user_name(),
            "age": 25,
            "email": faker.email(),
            "password": faker.password(length=10)
        }
        
        # Регистрируем пользователя
        register_response = await async_client.post("/users/register", json=user_data)
        user_id = register_response.json()["user_id"]
        
        # Первое удаление
        response1 = await async_client.delete(f"/users/{user_id}")
        assert response1.status_code == 204
        
        # Второе удаление (должно вернуть 404)
        response2 = await async_client.delete(f"/users/{user_id}")
        assert response2.status_code == 404