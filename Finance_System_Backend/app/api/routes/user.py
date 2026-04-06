from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.crud import user as crud

router = APIRouter(prefix="/users")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_user(username: str, role: str, db: Session = Depends(get_db)):
    return crud.create_user(db, username, role)

@router.get("/")
def get_users(db: Session = Depends(get_db)):
    return crud.get_users(db)