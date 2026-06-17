from fastapi import FastAPI

from database import engine, Base
from routers.product import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="E-Commerce API"
)

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "Welcome to E-Commerce API"
    }