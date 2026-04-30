# Задание 9.1 - Модели SQLAlchemy
from sqlalchemy import Column, Integer, String, Float, Text
from app.database import Base

class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    price = Column(Float, nullable=False)
    count = Column(Integer, nullable=False)
    # Поле description добавлено после миграции (Задание 9.1, пункт 6)
    description = Column(Text, nullable=False, default="No description")
    
    def __repr__(self):
        return f"<Product(id={self.id}, title='{self.title}', price={self.price}, count={self.count}, description='{self.description}')>"