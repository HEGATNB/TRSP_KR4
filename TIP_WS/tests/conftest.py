# Задание 11.1 и 11.2 - Настройка тестов
import pytest
from fastapi.testclient import TestClient
from httpx import AsyncClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import get_db, Base
from faker import Faker

fake = Faker()

# SQLite in-memory для тестов
TEST_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="session")
def test_client():
    """Фикстура для синхронного тестового клиента"""
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as client:
        yield client
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def async_client():
    """Фикстура для асинхронного тестового клиента"""
    return AsyncClient(app=app, base_url="http://test")

@pytest.fixture
def faker():
    """Фикстура для Faker"""
    return fake

@pytest.fixture
def test_db():
    """Фикстура для чистой БД между тестами"""
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)