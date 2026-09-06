from fastapi import Depends

from src.db.database import get_connection
from src.repository.car import CarRepository
from src.service.cars import CarService


def get_repository(connection = Depends(get_connection)):
    repository = CarRepository(connection)
    return repository

def get_service(repository = Depends(get_repository)):
    service = CarService(repository)
    return service