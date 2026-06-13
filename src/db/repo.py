import asyncio

import src.db.database as db
from src.security import hashed_password


async def find_user(mail):
    conn = await db.get_connection()
    async with conn.cursor() as cursor:
        await cursor.execute("select 1 from users where email=%s",(mail,))
    result = await cursor.fetchone()
    conn.close()
    if result is not None:
        return True
    else: return False


async def create_user(name:str, mail:str, password:str):
    if  await find_user(mail):
        return "Error Mail is already registered"


    conn = await db.get_connection()

    async with conn.cursor() as cursor:
        await cursor.execute("Insert into users (name,email,password) values (%s,%s,%s)",
                             (name,mail,hashed_password(password)))

        await conn.commit()
    conn.close()
    return "OK"

