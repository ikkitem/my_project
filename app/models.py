from sqlalchemy import Column, Integer, String
import database  # заменили относительный импорт

class Item(database.Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, unique=True)
    description = Column(String, nullable=True)
