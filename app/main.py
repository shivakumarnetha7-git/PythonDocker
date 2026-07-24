from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Sample FastAPI Docker App",
    version="0.1.0",
    description="A minimal FastAPI application packaged with Docker."
)

class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

@app.get("/")
async def read_root():
    return {"message": "Hello, FastAPI in Docker!"}

@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}

@app.post("/items/")
async def create_item(item: Item):
    total_price = item.price + (item.tax or 0)
    return {"item": item, "total_price": total_price}
