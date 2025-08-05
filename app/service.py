from sqlalchemy.orm import Session

from app import models, schemas 

def criar_item(db: Session, item: schemas.ItemCreate):
    db_item = models.Item(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


def obter_item(db: Session, item_id: int):
    return db.query(models.Item).filter(models.Item.id == item_id).first()

def alterar_item(db: Session, item_id: int, item: schemas.ItemCreate):
    db_item = obter_item(db, item_id)
    if db_item:
        for key, value in item.dict().items():
            setattr(db_item, key, value)
        db.commit()
        db.refresh(db_item)
        return db_item
    return None 

def excluir_item(db: Session, item_id: int):
    db_item = obter_item(db, item_id)
    if db_item:
        db.delete(db_item)
        db.commit()
        return db_item
    return None
