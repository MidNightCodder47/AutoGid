from typing import Annotated

from asyncpg import UniqueViolationError
from fastapi import HTTPException, status, Depends

from src.core.securtity import hash_password, create_refresh_token, verify_password, \
    decode_refresh_token, create_access_token

from src.repository.user import UserRepository
from src.schemas.auth import SignUpRequest, TokenPair, SignInRequest


class AuthService:
    def __init__(self,repository:UserRepository):
        self.repository = repository

    async def sign_up(self,request : SignUpRequest) -> TokenPair:
        try:
            check_user = await self.repository.find_user_by_mail(request.email)

            if not check_user:
                user = await self.repository.create_user(request.name,request.email,request.password)

            else: raise UniqueViolationError()

        except UniqueViolationError as e:
            raise HTTPException(status.HTTP_409_CONFLICT, "Email already registered") from e

        access_token =create_access_token(user)
        refresh_token = create_refresh_token(user)

        return TokenPair(access_token=access_token,refresh_token=refresh_token)


    async def sign_in(self,request:SignInRequest)-> TokenPair:
        user = await self.repository.find_user_by_mail(request.email)

        if not user:
            raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid credentials no user found")

        if not verify_password(request.password, user[3]):
            raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid credentials")

        access_token = create_access_token(user[0])
        refresh_token = create_refresh_token(user[0])

        return TokenPair(access_token=access_token,refresh_token=refresh_token)


    async def refresh(self,refresh_token:str)-> TokenPair:
        user_id = await decode_refresh_token(refresh_token)

        access = create_access_token(user_id)
        refresh = create_refresh_token(user_id)

        return TokenPair(access_token=access, refresh_token=refresh)