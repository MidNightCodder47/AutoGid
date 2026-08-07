from pydantic import BaseModel


class CarCreate(BaseModel):
    brand:str
    model:str
    user_id:int


class CarResponce(BaseModel):
    car_id:int
    brand:str
    model:str
    user_id:int