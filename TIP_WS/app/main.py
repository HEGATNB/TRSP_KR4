# Основное приложение FastAPI
from fastapi import FastAPI
from app.routers import products_router, users_router
from app.handlers import register_exception_handlers

app = FastAPI(
    title="FastAPI Project",
    description="Контрольная работа №4 - Технологии разработки серверных приложений",
    version="1.0.0"
)

# Регистрация обработчиков ошибок
register_exception_handlers(app)

# Регистрация роутеров
app.include_router(products_router)
app.include_router(users_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to FastAPI Project",
        "endpoints": {
            "products": "/products",
            "users": "/users"
        }
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}