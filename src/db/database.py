import aiomysql

async def get_connection():
    connection = await aiomysql.connect(
        host='localhost',
        port=3306,
        user='root',
        password='root',
        db='autogid'
    )
    return connection

