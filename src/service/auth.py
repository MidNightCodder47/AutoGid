from typing import Annotated

from asyncpg import UniqueViolationError
from fastapi import HTTPException, status, Depends

from src.core.securtity import hash_password, create_refresh_token, verify_password, \
    decode_refresh_token, create_access_token
from src.repository.user import UserRepository
from src.schemas.auth import SignUpRequest, TokenPair


class AuthService:
    def __init__(self,repository:Annotated[UserRepository, Depends()]):
        self.repository = repository

    async def sign_up(self,request = SignUpRequest) -> TokenPair:
        hashed =hash_password(request.password)

        try:
            user = await self.repository.create(request.email, hashed)
        except UniqueViolationError as e:
            raise HTTPException(status.HTTP_409_CONFLICT, "Email already registered") from e

        access_token =create_access_token(user['id'])
        refresh_token = create_refresh_token(user['id'])

        return TokenPair(access_token=access_token,refresh_token=refresh_token)

    async def sign_in(self,request:SignUpRequest)-> TokenPair:
        user = await self.repository.get_by_email(request.email)

        if not user:
            raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid credentials")

        if not verify_password(request.password, user["password_hash"]):
            raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid credentials")

        access_token = create_access_token(user['id'])
        refresh_token = create_refresh_token(user['id'])

        return TokenPair(access_token=access_token,refresh_token=refresh_token)

    async def refresh(self,refresh_token:str)-> TokenPair:
        user_id = await decode_refresh_token(refresh_token)

        access = create_access_token(user_id)
        refresh = create_refresh_token(user_id)


        return TokenPair(access_token=access, refresh_token=refresh)