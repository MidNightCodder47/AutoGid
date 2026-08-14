from fastapi import APIRouter
from starlette import status
from fastapi import Depends,HTTPException
from src.core.securtity import get_current_user_id

router = APIRouter(prefix="/garage",tags=["Garage"])

@router.get("/cars",status_code=status.HTTP_200_OK)
async def garage_cars(user_id: int = Depends(get_current_user_id))->dict:
    return {"uid":user_id,"cars":["asd"]}