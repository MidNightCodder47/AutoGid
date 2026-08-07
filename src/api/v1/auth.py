from fastapi import APIRouter,status,Body,Depends
from typing import Annotated
from src.schemas.auth import SignUpRequest,TokenPair
from src.service.auth import AuthService

router = APIRouter(prefix="/auth")

@router.post("/sign-up",status_code=status.HTTP_201_CREATED)
async def sign_up(
        request: Annotated[SignUpRequest,Body],
        auth_service:Annotated[AuthService,Depends()] ,
        ) -> TokenPair:
    return await auth_service.sign_up(request)


