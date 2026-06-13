import asyncio

from src.db.repo import create_user


async def main():
    res = await create_user("u2","t@ma.com","pass")
    print(res)
if __name__ == "__main__":
    asyncio.run(main())
