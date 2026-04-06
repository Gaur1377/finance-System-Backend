from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.crud import record as crud
from app.schemas.record import RecordCreate
from app.services.analytics import summary

router = APIRouter(prefix="/records")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_record(data: RecordCreate, db: Session = Depends(get_db)):
    return crud.create_record(db, data, user_id=1)

@router.get("/")
def get_records(db: Session = Depends(get_db)):
    return crud.get_records(db)

@router.get("/summary")
def get_summary(db: Session = Depends(get_db)):
    records = crud.get_records(db)
    return summary(records)