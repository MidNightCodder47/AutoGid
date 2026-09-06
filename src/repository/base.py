import aiomysql

import src.db.database as db

# перейти-посмотреть на конекшн пулл

class BaseRepository():
    def __init__(self,conn:aiomysql.Connection):
        self.conn=conn

    async def fetch_row(self, query: str, *args):
        async with self.conn.cursor() as cursor:
            await cursor.execute(query, *args)

            await self.conn.commit()
            result = await cursor.fetchone()
            return result


    async def fetch_all(self, query: str, *args):
        async with self.conn.cursor() as cursor:
            await cursor.execute(query, *args)
            await self.conn.commit()
        return await cursor.fetchall()


    async def execute(self, query: str, *args) :
        async with self.conn.cursor() as cursor:
            await cursor.execute(query, *args)
            await self.conn.commit()
        return await cursor.lastrowid

