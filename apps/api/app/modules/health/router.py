
from fastapi import APIRouter, HTTPException

from app.core.database import check_database_connection

router = APIRouter()


@router.get("/")
async def health_check():
    return {
        "status": "healthy",
        "service": "FrontDesk AI API"
    }


@router.get("/database")
async def database_health_check():
    try:
        check_database_connection()

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )
