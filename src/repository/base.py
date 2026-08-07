import src.db.database as db

class BaseRepository():
    def __init__(self,conn:db.get_connection()):
        self.conn=conn
    async def fetch_row(self, query: str, *args):
        async with self.conn.cursor() as cursor:
            await cursor.execute(query, *args)
            await self.conn.commit()
        return cursor.fetchone()

    async def fetch_all(self, query: str, *args):
        async with self.conn.cursor() as cursor:
            await cursor.execute(query, *args)
            await self.conn.commit()
        return cursor.fetchall()


    # async def fetch_val(self, query: str, *args):
    #     return await self.conn.fetchval(query, *args)


    async def execute(self, query: str, *args) -> str:
        async with self.conn.cursor() as cursor:
            await cursor.execute(query, *args)
            await self.conn.commit()
        return cursor.lastrowid

