# Задание 11.1 - Модульные тесты для продуктов
import pytest
from app.models import Product
from app.schemas import ProductCreate

class TestProductsAPI:
    """Тесты для продуктовых эндпоинтов"""
    
    def test_create_product_success(self, test_client):
        """Тест успешного создания продукта"""
        product_data = {
            "title": "Test Product",
            "price": 99.99,
            "count": 10,
            "description": "Test description"
        }
        
        response = test_client.post("/products/", json=product_data)
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == product_data["title"]
        assert data["price"] == product_data["price"]
        assert data["count"] == product_data["count"]
        assert "id" in data
    
    def test_create_product_without_description(self, test_client):
        """Тест создания продукта без описания"""
        product_data = {
            "title": "Simple Product",
            "price": 49.99,
            "count": 5
        }
        
        response = test_client.post("/products/", json=product_data)
        assert response.status_code == 201
        data = response.json()
        assert data["description"] == "No description"
    
    def test_create_product_invalid_price(self, test_client):
        """Тест создания продукта с невалидной ценой"""
        product_data = {
            "title": "Invalid Product",
            "price": -10.0,
            "count": 5
        }
        
        response = test_client.post("/products/", json=product_data)
        assert response.status_code == 422
    
    def test_get_product_success(self, test_client):
        """Тест успешного получения продукта"""
        # Сначала создаем продукт
        product_data = {
            "title": "Get Test Product",
            "price": 29.99,
            "count": 3
        }
        create_response = test_client.post("/products/", json=product_data)
        product_id = create_response.json()["id"]
        
        # Получаем продукт
        response = test_client.get(f"/products/{product_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == product_id
        assert data["title"] == product_data["title"]
    
    def test_get_product_not_found(self, test_client):
        """Тест получения несуществующего продукта"""
        response = test_client.get("/products/99999")
        assert response.status_code == 404
        data = response.json()
        assert "Product with id 99999 not found" in data["message"]
    
    def test_update_product_success(self, test_client):
        """Тест успешного обновления продукта"""
        # Создаем продукт
        product_data = {
            "title": "Update Test",
            "price": 19.99,
            "count": 7
        }
        create_response = test_client.post("/products/", json=product_data)
        product_id = create_response.json()["id"]
        
        # Обновляем продукт
        update_data = {"title": "Updated Title", "price": 24.99}
        response = test_client.put(f"/products/{product_id}", json=update_data)
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated Title"
        assert data["price"] == 24.99
    
    def test_delete_product_success(self, test_client):
        """Тест успешного удаления продукта"""
        # Создаем продукт
        product_data = {
            "title": "Delete Test",
            "price": 9.99,
            "count": 1
        }
        create_response = test_client.post("/products/", json=product_data)
        product_id = create_response.json()["id"]
        
        # Удаляем продукт
        response = test_client.delete(f"/products/{product_id}")
        assert response.status_code == 204
        
        # Проверяем, что продукт удален
        get_response = test_client.get(f"/products/{product_id}")
        assert get_response.status_code == 404
    
    def test_purchase_product_success(self, test_client):
        """Тест успешной покупки продукта"""
        # Создаем продукт с достаточным количеством
        product_data = {
            "title": "Purchase Test",
            "price": 15.99,
            "count": 10
        }
        create_response = test_client.post("/products/", json=product_data)
        product_id = create_response.json()["id"]
        
        # Покупаем 3 единицы
        response = test_client.post(f"/products/{product_id}/purchase/3")
        assert response.status_code == 200
        data = response.json()
        assert data["remaining"] == 7
    
    def test_purchase_product_insufficient_stock(self, test_client):
        """Тест покупки при недостаточном количестве"""
        # Создаем продукт с ограниченным количеством
        product_data = {
            "title": "Stock Test",
            "price": 5.99,
            "count": 2
        }
        create_response = test_client.post("/products/", json=product_data)
        product_id = create_response.json()["id"]
        
        # Пытаемся купить больше, чем есть
        response = test_client.post(f"/products/{product_id}/purchase/5")
        assert response.status_code == 400
        data = response.json()
        assert "Insufficient stock" in data["message"]