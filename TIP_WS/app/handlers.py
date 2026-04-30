# Задание 10.1 и 10.2 - Обработчики ошибок
from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.exceptions import CustomExceptionA, CustomExceptionB
from app.schemas import ErrorResponse

def register_exception_handlers(app):
    """Регистрация пользовательских обработчиков ошибок"""
    
    @app.exception_handler(CustomExceptionA)
    async def custom_exception_a_handler(request: Request, exc: CustomExceptionA):
        return JSONResponse(
            status_code=exc.status_code,
            content=ErrorResponse(
                status_code=exc.status_code,
                error_type="CustomExceptionA",
                message=str(exc.detail)
            ).model_dump()
        )
    
    @app.exception_handler(CustomExceptionB)
    async def custom_exception_b_handler(request: Request, exc: CustomExceptionB):
        return JSONResponse(
            status_code=exc.status_code,
            content=ErrorResponse(
                status_code=exc.status_code,
                error_type="CustomExceptionB",
                message=str(exc.detail)
            ).model_dump()
        )
    
    # Задание 10.2 - Пользовательская обработка ошибок валидации
    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        errors = []
        for error in exc.errors():
            errors.append({
                "field": ".".join(str(loc) for loc in error["loc"]),
                "message": error["msg"],
                "type": error["type"]
            })
        
        return JSONResponse(
            status_code=422,
            content=ErrorResponse(
                status_code=422,
                error_type="ValidationError",
                message="Request validation failed",
                detail=str(errors)
            ).model_dump()
        )