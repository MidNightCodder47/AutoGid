from aiomysql import Connection
from fastapi import APIRouter,status,Body,Depends
from typing import Annotated

from src.db.database import get_connection
from src.repository.user import UserRepository
from src.schemas.auth import SignUpRequest, TokenPair, SignInRequest
from src.service.auth import AuthService

from fastapi.security.oauth2 import OAuth2PasswordRequestForm
# сменить на бирер токен схема


router = APIRouter(prefix="/auth")

@router.post("/sign-up", status_code=status.HTTP_201_CREATED)
async def sign_up(
        request: Annotated[SignUpRequest,Body],
        connection: Connection = Depends(get_connection),
) -> TokenPair:
    repository = UserRepository(connection)
    auth_service = AuthService(repository)
    return await auth_service.sign_up(request)

@router.post("/sign-in", status_code=status.HTTP_202_ACCEPTED, response_model=TokenPair,)
async def sign_in(
        form_data: OAuth2PasswordRequestForm = Depends(),
        connection: Connection = Depends(get_connection),
) -> TokenPair:
    repository = UserRepository(connection)
    auth_service = AuthService(repository)
    request = SignInRequest(email=form_data.username, password=form_data.password)

    return await auth_service.sign_in(request)



