from fastapi import Request
from fastapi.responses import JSONResponse

from incident_accident.core.exceptions import AppError


def ok(data=None, message: str = "OK"):
    return {"success": True, "message": message, "data": data}


def error(message: str, status_code: int = 400):
    return JSONResponse(status_code=status_code, content={"success": False, "message": message})


async def app_error_handler(_: Request, exc: AppError) -> JSONResponse:
    return error(message=exc.message, status_code=exc.status_code)


async def unhandled_exception_handler(_: Request, exc: Exception) -> JSONResponse:
    return error(message=str(exc), status_code=500)
