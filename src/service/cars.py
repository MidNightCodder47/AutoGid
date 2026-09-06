import logging

from fastapi import HTTPException,status

from src.repository.car import CarRepository

logger = logging.getLogger(__name__)

class CarService:
    def __init__(self,repository:CarRepository):
        self.repository = repository


    async def get_cars(self,uid:int):
        list_cars = await self.repository.get_cars(uid)
        logger.info(list_cars)
        if not list_cars:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No cars found")
        else:
            return list_cars