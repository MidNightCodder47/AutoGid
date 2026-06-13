import asyncio

import src.db.database as db
from src.repository.base import BaseRepository
from src.security import hashed_password

class UserRepository(BaseRepository):
    async def find_user(mail):
        conn = await db.get_connection()
        async with conn.cursor() as cursor:
            await cursor.execute("select 1 from users where email=%s",(mail,))
        result = await cursor.fetchone()



    #
    # async def create_user(name:str, mail:str, password:str):
    #
    #
    #     conn = await db.get_connection()
    #
    #     async with conn.cursor() as cursor:
    #         await cursor.execute("Insert into users (name,email,password) values (%s,%s,%s)",
    #                              (name,mail,hashed_password(password)))
    #
    #         await conn.commit()
    #     conn.close()
    #     return "OK"
    #
