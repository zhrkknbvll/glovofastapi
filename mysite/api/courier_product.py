from fastapi import APIRouter, HTTPException, Depends
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List
from mysite.database.models import CourierProduct
from mysite.database.schema import CourierProductInputSchema, CourierProductOutSchema

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

courier_router = APIRouter(prefix='/couriers', tags=['Courier'])

@courier_router.post('/', response_model=CourierProductOutSchema)
async def create_courier(courier: CourierProductInputSchema, db: Session = Depends(get_db)):
    courier_db = CourierProduct(**courier.dict())
    db.add(courier_db)
    db.commit()
    db.refresh(courier_db)
    return courier_db

@courier_router.get('/', response_model=List[CourierProductOutSchema])
async def list_couriers(db: Session = Depends(get_db)):
    return db.query(CourierProduct).all()

@courier_router.get('/{courier_id}', response_model=CourierProductOutSchema)
async def get_courier(courier_id: int, db: Session = Depends(get_db)):
    courier_db = db.query(CourierProduct).filter(CourierProduct.id == courier_id).first()
    if not courier_db:
        raise HTTPException(detail='Courier not found', status_code=404)
    return courier_db

@courier_router.put('/{courier_id}', response_model=dict)
async def update_courier(courier_id: int, courier: CourierProductInputSchema, db: Session = Depends(get_db)):
    courier_db = db.query(CourierProduct).filter(CourierProduct.id == courier_id).first()
    if not courier_db:
        raise HTTPException(detail='Courier not found', status_code=404)
    for courier_key, courier_value in courier.dict().items():
        setattr(courier_db, courier_key, courier_value)
    db.commit()
    db.refresh(courier_db)
    return {'message': 'Courier был успешно изменен!'}

@courier_router.delete('/{courier_id}', response_model=dict)
async def delete_courier(courier_id: int, db: Session = Depends(get_db)):
    courier_db = db.query(CourierProduct).filter(CourierProduct.id == courier_id).first()
    if not courier_db:
        raise HTTPException(detail='Courier not found', status_code=404)
    db.delete(courier_db)
    db.commit()
    return {'message': 'Courier был успешно удален!'}