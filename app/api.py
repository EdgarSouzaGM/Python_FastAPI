from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app import models, schemas, service, database
from fastapi import HTTPException

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/itens/", response_model=schemas.Item)
def criar_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    try:
        return service.criar_item(db, item)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Erro ao criar item: {str(e)}")
    

@app.get("/itens/{item_id}", response_model=schemas.Item)
def obter_item(item_id: int, db: Session = Depends(get_db)):
    item = service.obter_item(db, item_id)
    if item:
        return item
    raise HTTPException(status_code=404, detail="Item não encontrado")


@app.put("/itens/{item_id}", response_model=schemas.Item)
def alterar_item(item_id: int, item: schemas.ItemCreate, db: Session = Depends(get_db)):
    updated_item = service.alterar_item(db, item_id, item)
    if updated_item:
        return updated_item
    raise HTTPException(status_code=404, detail="Item não encontrado")

@app.delete("/itens/{item_id}", response_model=schemas.Item)
def excluir_item(item_id: int, db: Session = Depends(get_db)):
    deleted_item = service.excluir_item(db, item_id)
    if deleted_item:
        return deleted_item
    raise HTTPException(status_code=404, detail="Item não encontrado")

