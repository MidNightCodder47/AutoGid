from fastapi import FastAPI
from src.api.v1.auth import router as auth_router
from src.core.config import settings

app = FastAPI()
app.include_router(auth_router)

@app.get("/")
async def root():
    return {"message": "Hello World"}

