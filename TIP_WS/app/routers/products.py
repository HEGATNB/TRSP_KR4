# Задание 9.1 и 10.1 - Роутер для продуктов
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Product
from app.schemas import ProductCreate, ProductResponse, ProductUpdate
from app.exceptions import ProductNotFoundError, InsufficientStockError

router = APIRouter(prefix="/products", tags=["products"])

@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    """Создание нового продукта"""
    db_product = Product(
        title=product.title,
        price=product.price,
        count=product.count,
        description=product.description or "No description"
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@router.get("/", response_model=List[ProductResponse])
def get_all_products(db: Session = Depends(get_db)):
    """Получение всех продуктов"""
    products = db.query(Product).all()
    return products

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    """Получение продукта по ID"""
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        # Задание 10.1 - вызов пользовательского исключения
        raise ProductNotFoundError(product_id)
    return product

@router.put("/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, product_update: ProductUpdate, db: Session = Depends(get_db)):
    """Обновление продукта"""
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise ProductNotFoundError(product_id)
    
    update_data = product_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(product, field, value)
    
    db.commit()
    db.refresh(product)
    return product

@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    """Удаление продукта"""
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise ProductNotFoundError(product_id)
    
    db.delete(product)
    db.commit()
    return None

@router.post("/{product_id}/purchase/{quantity}")
def purchase_product(product_id: int, quantity: int, db: Session = Depends(get_db)):
    """Задание 10.1 - Покупка продукта с проверкой остатков"""
    if quantity <= 0:
        raise CustomExceptionA(detail="Quantity must be greater than 0")
    
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise ProductNotFoundError(product_id)
    
    if product.count < quantity:
        raise InsufficientStockError(product_id, product.count, quantity)
    
    product.count -= quantity
    db.commit()
    
    return {"message": f"Successfully purchased {quantity} of product {product.title}", "remaining": product.count}