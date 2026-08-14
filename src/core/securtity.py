import datetime
import uuid


import jwt
from fastapi import HTTPException,status
from fastapi.params import Depends
from passlib.hash import argon2


from src.core.config import settings

_private_key: str | None = None
_public_key: str | None = None

def load_keys() -> None :
    global _private_key,_public_key
    with open(settings.JWT_PRIVATE_KEY_PATH) as f:
        _private_key = f.read()
    with open(settings.JWT_PUBLIC_KEY_PATH) as f:
        _public_key = f.read()

def hash_password(password:str)-> str:
    return argon2.using(
        memory_cost=131072,
        time_cost=3,
        parallelism=4,
        salt_len=64,
        digest_size=64,
    ).hash(password)

def verify_password(password:str,hashed:str)->bool:
    return argon2.verify(password, hashed)


def create_access_token(user_id:int)->str:
    now = datetime.datetime.now(datetime.UTC)
    payload = {
        "sub": str(user_id),
        "type":"access",
        "iat": now,
        "exp": now + datetime.timedelta(seconds=settings.ACCESS_TOKEN_LIFETIME),
        "jti": str(uuid.uuid4()),
    }
    return jwt.encode(payload, _private_key, algorithm=settings.JWT_ALGORITHM)

def create_refresh_token(user_id:int)->str:
    now = datetime.datetime.now(datetime.UTC)
    payload = {
        "sub": str(user_id),
        "type": "refresh",
        "iat": now,
        "exp": now + datetime.timedelta(seconds=settings.REFRESH_TOKEN_LIFETIME),
        "jti": str(uuid.uuid4()),
    }
    return jwt.encode(payload, _private_key, algorithm=settings.JWT_ALGORITHM)

def decode_access_token(token:str)->int:
    try:
        payload = jwt.decode(token, _public_key, algorithms=[settings.JWT_ALGORITHM])
    except jwt.ExpiredSignatureError as e:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Token expired") from e
    except jwt.InvalidTokenError as e:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid token") from e

    if payload.get("type") != "access":
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid token type")

    return int(payload["sub"])

def decode_refresh_token(token:str)->int:
    try:
        payload =jwt.decode(token, _public_key, algorithms=[settings.JWT_ALGORITHM])
    except jwt.ExpiredSignatureError as e:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Refresh token expired") from e
    except jwt.InvalidTokenError as e:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid refresh token") from e

    if payload.get("type") != "refresh":
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid token type")

    user_id = int(payload["sub"])
    jti = payload["jti"]

    return user_id


def get_current_user_id():
    current_user_id:int = (decode_access_token("eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyMiIsInR5cGUiOiJhY2Nlc3MiLCJpYXQiOjE3ODY2NjMxODcsImV4cCI6MTc4NjY2Njc4NywianRpIjoiY2VhNGZmZmUtYTAxNC00ZjI2LTkxOTUtOWUyNjRlNmJmYjA4In0.sBjZzb1lVsGpGL7IP5QpRWuUIXW_sT-G1R8JSLlF4KG-4ESB1qALp1HWgQCcmhsd3O4RClqD9KLb4sshSWalBQ"))
    return current_user_id
