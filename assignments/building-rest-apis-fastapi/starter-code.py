from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict

app = FastAPI(title="Building REST APIs with FastAPI")


class Item(BaseModel):
    id: int
    name: str
    description: str | None = None


# In-memory "database"
items: Dict[int, Item] = {}
next_id = 1


@app.get("/items", response_model=list[Item])
def list_items():
    return list(items.values())


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    item = items.get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.post("/items", response_model=Item, status_code=201)
def create_item(payload: Item):
    global next_id
    # Ignore provided id and assign our own
    payload.id = next_id
    items[next_id] = payload
    next_id += 1
    return payload


@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, payload: Item):
    stored = items.get(item_id)
    if not stored:
        raise HTTPException(status_code=404, detail="Item not found")
    payload.id = item_id
    items[item_id] = payload
    return payload


@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    if item_id in items:
        del items[item_id]
        return
    raise HTTPException(status_code=404, detail="Item not found")
