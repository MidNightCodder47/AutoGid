from src.repository.base import BaseRepository


class CarRepository(BaseRepository):
    async def get_cars(self, uid:int):
        try:
            res = await self.fetch_all("""
            SELECT * 
            FROM cars c 
            join car_user cu on c.id = cu.id_car
            where cu.id_user = %s""",(uid,))
            print(res)
            return  res
        except Exception as e:
            print(e)