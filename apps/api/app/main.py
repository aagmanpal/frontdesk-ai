
from fastapi import FastAPI
from app.core.config import settings
from app.api.router import api_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI-powered receptionist and salon management platform"
)

app.include_router(
    api_router,
    prefix="/api/v1"
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to FrontDesk AI!",
        "status": "running",
        "version": settings.APP_VERSION
    }
