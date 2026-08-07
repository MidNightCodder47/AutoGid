import asyncio

import src.db.database as db
from src.repository.base import BaseRepository
from src.core.securtity import hash_password


class UserRepository(BaseRepository):

    async def create_user(self,name:str, mail:str, password:str):
        return await self.execute("""
        Insert into users (name,email,password)
        values (%s,%s,%s)
        """,
         (name,
          mail,
          hash_password(password))
        )




    # `async def find_user(self,mail):
    #
    #     async with conn.cursor() as cursor:
    #         await cursor.execute("select 1 from users where mail=%s",(mail,))
    #     result = await cursor.fetchone()
    #


