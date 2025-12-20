from fastapi import FastAPI, HTTPException
from models import TodoItem, TodoItemUpdate
import services
from db import init_db
app = FastAPI(title="TODO Service")

init_db()

@app.post("/items")
def create_item(item: TodoItem):
    item_id = services.create_item(item.title, item.description, item.completed)
    return {"id": item_id, **item.dict()}

@app.get("/items")
def get_items():
    return services.get_all_items()

@app.get("/items/{item_id}")
def get_item(item_id: int):
    item = services.get_item_by_id(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@app.put("/items/{item_id}")
def update_item(item_id: int, item: TodoItemUpdate):
    updated = services.update_item(item_id, item.dict(exclude_none=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message": "Item updated", "id": item_id}

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    deleted = services.delete_item(item_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message": "Item deleted", "id": item_id}
