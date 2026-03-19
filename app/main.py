from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional

import models
import database
import crud

app = FastAPI()

@app.on_event("startup")
def on_startup():
    models.Base = database.Base
    database.Base.metadata.create_all(bind=database.engine)

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI + Postgres"}

@app.post("/items/")
def create_item_endpoint(title: str, description: Optional[str] = None, db: Session = Depends(get_db)):
    return crud.create_item(db, title, description)

@app.get("/items/{item_id}")
def read_item(item_id: int, db: Session = Depends(get_db)):
    item = crud.get_item(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


