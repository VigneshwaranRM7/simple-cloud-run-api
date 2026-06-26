from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI(title="Simple Cloud Run API")


class Item(BaseModel):
    name: str
    description: str = ""


@app.get("/")
def root():
    return {"message": "Hello from Cloud Run!", "timestamp": datetime.utcnow().isoformat()}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/items/{item_id}")
def get_item(item_id: int, q: str = None):
    return {"item_id": item_id, "query": q}


@app.post("/items")
def create_item(item: Item):
    return {"created": True, "item": item}
