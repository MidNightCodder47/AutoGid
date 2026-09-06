from aiomysql import Connection
from fastapi import APIRouter
from starlette import status
from fastapi import Depends,HTTPException

from src.api.v1.dependencies import get_service
from src.core.securtity import get_current_user_id
from src.db.database import get_connection
from src.repository.car import CarRepository
from src.service.cars import CarService

router = APIRouter(prefix="/garage",tags=["Garage"])

@router.get("/cars",status_code=status.HTTP_200_OK)
async def garage_cars(user_id: int = Depends(get_current_user_id),service = Depends(get_service)):
    return await service.get_cars(user_id)