from aiomysql import Connection
from fastapi import APIRouter,status,Body,Depends
from typing import Annotated

from src.db.database import get_connection
from src.repository.user import UserRepository
from src.schemas.auth import SignUpRequest, TokenPair, SignInRequest
from src.service.auth import AuthService

router = APIRouter(prefix="/auth")

@router.post("/sign-up",status_code=status.HTTP_201_CREATED)
async def sign_up(
        request: Annotated[SignUpRequest,Body],
        connection: Connection = Depends(get_connection),
        ) -> TokenPair:
    repository = UserRepository(connection)
    auth_service = AuthService(repository)
    return await auth_service.sign_up(request)

@router.post("/sign-in",status_code=status.HTTP_202_ACCEPTED)
async def sign_in(
        request: Annotated[SignInRequest,Body],
        connection: Connection = Depends(get_connection),
        ) -> TokenPair:
    repository = UserRepository(connection)
    auth_service = AuthService(repository)
    return await auth_service.sign_in(request)



