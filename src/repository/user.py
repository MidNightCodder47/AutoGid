import asyncio

from asyncpg import UniqueViolationError

import src.db.database as db
from src.repository.base import BaseRepository
from src.core.securtity import hash_password, verify_password


class UserRepository(BaseRepository):

    async def create_user(self,name:str, mail:str, password:str):
        try:
            hashed_password = hash_password(password)

            return await self.execute("""
            Insert into users (name,mail,password)
            values (%s,%s,%s)
            """,
             (name,
              mail,
              hashed_password)
            )
        except Exception as e:
            print("Error creating user",e)

    async def find_user_by_mail(self, mail:str):
        result = await self.fetch_row("""
        select * from users where mail=%s
        """,
         (mail,)
        )

        return result






