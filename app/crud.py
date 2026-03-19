from sqlalchemy.orm import Session
import models

def get_item(db: Session, item_id: int):
    return db.query(models.Item).filter(models.Item.id == item_id).first()

def create_item(db: Session, title: str, description: str | None = None):
    item = models.Item(title=title, description=description)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item
