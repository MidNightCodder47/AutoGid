from fastapi import FastAPI
from src.api.v1.auth import router as auth_router
from src.core.config import settings
from src.core.securtity import load_keys
from src.api.v1.user_garage import router as garage_router

app = FastAPI()
load_keys()
app.include_router(auth_router)
app.include_router(garage_router)

@app.get("/")
async def root():
    return {"message": "Hello World"}

# подключить поэтри и ruff