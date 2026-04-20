from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from incident_accident.api.v1.router import api_router
from incident_accident.core.config import get_settings
from incident_accident.core.exceptions import AppError
from incident_accident.core.logging import configure_logging
from incident_accident.core.middleware import SecurityHeadersMiddleware
from incident_accident.core.responses import app_error_handler, unhandled_exception_handler


def create_app() -> FastAPI:
    settings = get_settings()
    configure_logging()

    app = FastAPI(title=settings.app_name, version=settings.app_version)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"] if settings.cors_origins == "*" else settings.cors_origins.split(","),
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.add_middleware(SecurityHeadersMiddleware)

    app.add_exception_handler(AppError, app_error_handler)
    app.add_exception_handler(Exception, unhandled_exception_handler)

    app.include_router(api_router, prefix=settings.api_prefix)
    return app


app = create_app()
